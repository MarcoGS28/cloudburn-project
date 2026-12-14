import { useCallback, useEffect, useState } from "react";
import FinalReportScreen from "./components/FinalReportScreen.jsx";
import GameplayScreen from "./components/GameplayScreen.jsx";
import InfoModal from "./components/InfoModal.jsx";
import LandingScreen from "./components/LandingScreen.jsx";
import LobbyScreen from "./components/LobbyScreen.jsx";
import WelcomeBriefing from "./components/WelcomeBriefing.jsx";
import {
  fetchLeaderboard,
  fetchScenarios,
  fetchStats,
  requestPostMortem,
  submitRun,
} from "./services/api.js";

const DEFAULT_STATS = { budget: 75, security: 75, stability: 75 };

function clamp(value) {
  return Math.max(0, Math.min(100, value));
}

function buildNodeStates(activeNode, phase, quality, stats) {
  const states = {
    web: stats.stability < 40 ? "warning" : "ok",
    compute: stats.budget < 40 ? "warning" : "ok",
    data: "ok",
    ai_security: stats.security < 45 ? "warning" : "ok",
  };

  if (!activeNode) return states;

  if (phase === "crisis") {
    states[activeNode] = "critical";
  } else if (quality === "best") {
    states[activeNode] = "stabilized";
  } else if (quality === "tradeoff") {
    states[activeNode] = "warning";
  } else {
    states[activeNode] = "damaged";
  }
  return states;
}

export default function App() {
  const [screen, setScreen] = useState("landing");
  const [alias, setAlias] = useState("");
  const [mode, setMode] = useState("daily");
  const [infoTopic, setInfoTopic] = useState(null);

  const [scenarios, setScenarios] = useState([]);
  const [totalDays, setTotalDays] = useState(6);
  const [incidentIndex, setIncidentIndex] = useState(0);
  const [stats, setStats] = useState(DEFAULT_STATS);
  const [score, setScore] = useState(0);
  const [decisions, setDecisions] = useState([]);
  const [selectedOutcome, setSelectedOutcome] = useState(null);
  const [showHint, setShowHint] = useState(false);
  const [hintsUsed, setHintsUsed] = useState(0);
  const [isGameOverPending, setIsGameOverPending] = useState(false);

  const [turnSeconds, setTurnSeconds] = useState(0);
  const [elapsedSeconds, setElapsedSeconds] = useState(0);

  const [isLoading, setIsLoading] = useState(false);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [error, setError] = useState("");

  const [runResult, setRunResult] = useState(null);
  const [postMortem, setPostMortem] = useState(null);
  const [leaderboard, setLeaderboard] = useState([]);
  const [leaderboardLoading, setLeaderboardLoading] = useState(true);
  const [communityStats, setCommunityStats] = useState(null);

  const loadLeaderboard = useCallback(async () => {
    setLeaderboardLoading(true);
    try {
      const data = await fetchLeaderboard(10);
      setLeaderboard(data.entries || []);
    } catch {
      setLeaderboard([]);
    } finally {
      setLeaderboardLoading(false);
    }
  }, []);

  useEffect(() => {
    loadLeaderboard();
  }, [loadLeaderboard]);

  useEffect(() => {
    if (screen !== "playing" || selectedOutcome) return undefined;
    const timer = window.setInterval(() => {
      setTurnSeconds((prev) => prev + 1);
      setElapsedSeconds((prev) => prev + 1);
    }, 1000);
    return () => window.clearInterval(timer);
  }, [screen, selectedOutcome]);

  async function handlePrepareShift(forcedMode = null) {
    const selectedMode = forcedMode || mode;
    if (forcedMode) setMode(forcedMode);

    const cleanedAlias = alias.trim();
    if (cleanedAlias.length < 2) {
      setError("Escribe un alias de al menos 2 caracteres para entrar a tu turno.");
      setScreen("lobby");
      return;
    }

    setError("");
    setIsLoading(true);
    try {
      const data = await fetchScenarios(selectedMode);
      setScenarios(data.scenarios || []);
      setTotalDays(data.days || 6);
      setIncidentIndex(0);
      setStats(data.initialStats || DEFAULT_STATS);
      setScore(0);
      setDecisions([]);
      setSelectedOutcome(null);
      setShowHint(false);
      setHintsUsed(0);
      setIsGameOverPending(false);
      setTurnSeconds(0);
      setElapsedSeconds(0);
      setRunResult(null);
      setPostMortem(null);
      setScreen("welcome");
    } catch (err) {
      setError(`No se pudo cargar la partida: ${err.message}`);
    } finally {
      setIsLoading(false);
    }
  }

  const currentScenario = scenarios[incidentIndex];
  const nextScenario = scenarios[incidentIndex + 1] || null;

  const handleRequestHint = useCallback(() => {
    if (showHint || selectedOutcome) return;
    setShowHint(true);
    setHintsUsed((prev) => prev + 1);
  }, [showHint, selectedOutcome]);

  const handleChooseOption = useCallback(
    (option, keyLabel) => {
      if (!currentScenario || selectedOutcome) return;

      const nextStats = {
        budget: clamp(stats.budget + option.effects.budget),
        security: clamp(stats.security + option.effects.security),
        stability: clamp(stats.stability + option.effects.stability),
      };

      const turnPoints =
        option.quality === "best" ? 95 : option.quality === "tradeoff" ? 50 : 15;

      const failedNow =
        nextStats.budget <= 0 || nextStats.security <= 0 || nextStats.stability <= 0;

      setStats(nextStats);
      setScore((prev) => prev + turnPoints);
      setDecisions((prev) => [
        ...prev,
        { scenarioId: currentScenario.id, optionId: option.id },
      ]);
      setSelectedOutcome({ option, keyLabel, turnPoints });
      setIsGameOverPending(failedNow);
    },
    [currentScenario, selectedOutcome, stats]
  );

  const finishAndSubmitRun = useCallback(async () => {
    setIsSubmitting(true);
    try {
      const result = await submitRun({
        alias: alias.trim() || "operador_anon",
        mode,
        elapsedSeconds: Math.max(15, elapsedSeconds),
        decisions,
      });
      setRunResult(result);

      const postMortemPromise = requestPostMortem({
        mode,
        survived: result.survived,
        failedMetric: result.failedMetric,
        finalStats: result.finalStats,
        decisions: result.verifiedDecisions || decisions,
      }).catch(() => null);

      if (mode === "daily") {
        const [pmData, lbData, statsData] = await Promise.all([
          postMortemPromise,
          fetchLeaderboard(10).catch(() => ({ entries: [] })),
          fetchStats().catch(() => null),
        ]);
        setPostMortem(pmData);
        setLeaderboard(lbData.entries || []);
        setCommunityStats(statsData);
      } else {
        const pmData = await postMortemPromise;
        setPostMortem(pmData);
      }
      setScreen("report");
    } catch (err) {
      setError(`No se pudo guardar tu partida: ${err.message}`);
      setScreen("lobby");
    } finally {
      setIsSubmitting(false);
    }
  }, [alias, mode, elapsedSeconds, decisions]);

  const handleNextDay = useCallback(() => {
    if (isSubmitting) return;
    const isEnd = isGameOverPending || incidentIndex + 1 >= scenarios.length;
    if (isEnd) {
      finishAndSubmitRun();
      return;
    }
    setIncidentIndex((prev) => prev + 1);
    setSelectedOutcome(null);
    setShowHint(false);
    setTurnSeconds(0);
  }, [isSubmitting, isGameOverPending, incidentIndex, scenarios.length, finishAndSubmitRun]);

  function handlePlayAgain() {
    setScreen("lobby");
    loadLeaderboard();
  }

  const nodeStates = buildNodeStates(
    currentScenario?.node,
    selectedOutcome ? "outcome" : "crisis",
    selectedOutcome?.option?.quality,
    stats
  );

  return (
    <>
      {screen === "landing" && (
        <LandingScreen
          onGoToLobby={() => setScreen("lobby")}
          onOpenInfo={setInfoTopic}
        />
      )}

      {screen === "lobby" && (
        <LobbyScreen
          alias={alias}
          onAliasChange={setAlias}
          mode={mode}
          onModeChange={setMode}
          onStart={() => handlePrepareShift()}
          onBackToLanding={() => setScreen("landing")}
          isLoading={isLoading}
          error={error}
          leaderboard={leaderboard}
          leaderboardLoading={leaderboardLoading}
          onOpenInfo={setInfoTopic}
        />
      )}

      {screen === "welcome" && (
        <WelcomeBriefing
          alias={alias}
          mode={mode}
          onBeginShift={() => setScreen("playing")}
          onBack={() => setScreen("lobby")}
        />
      )}

      {screen === "playing" && currentScenario && (
        <GameplayScreen
          scenario={currentScenario}
          nextScenario={nextScenario}
          incidentNumber={incidentIndex + 1}
          totalIncidents={scenarios.length}
          totalDays={totalDays}
          mode={mode}
          stats={stats}
          score={score}
          nodeStates={nodeStates}
          turnSeconds={turnSeconds}
          selectedOutcome={selectedOutcome}
          showHint={showHint}
          isGameOverPending={isGameOverPending}
          isSubmitting={isSubmitting}
          onChooseOption={handleChooseOption}
          onRequestHint={handleRequestHint}
          onNextDay={handleNextDay}
        />
      )}

      {screen === "report" && runResult && (
        <FinalReportScreen
          runResult={runResult}
          postMortem={postMortem}
          leaderboard={leaderboard}
          stats={communityStats}
          hintsUsed={hintsUsed}
          onPlayAgain={handlePlayAgain}
          onOpenInfo={setInfoTopic}
        />
      )}

      <InfoModal topic={infoTopic} onClose={() => setInfoTopic(null)} />
    </>
  );
}
