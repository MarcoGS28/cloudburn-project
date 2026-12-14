// Barra segmentada en 10 bloques LED reutilizable en el HUD oscuro y el reporte claro.
export function getMetricPalette(value, theme = "dark") {
  if (value >= 60) {
    return theme === "dark"
      ? { bar: "bg-[#2EBD6B]", text: "text-[#2EBD6B]" }
      : { bar: "bg-[#58DF89]", text: "text-[#006D38]" };
  }
  if (value >= 35) {
    return theme === "dark"
      ? { bar: "bg-[#F5A623]", text: "text-[#F5A623]" }
      : { bar: "bg-[#F5A623]", text: "text-[#92400E]" };
  }
  return theme === "dark"
    ? { bar: "bg-[#E5484D]", text: "text-[#E5484D]" }
    : { bar: "bg-[#E5484D]", text: "text-[#BA1A1A]" };
}

export default function SegmentedBar({
  value,
  theme = "dark",
  forceColor = null,
  size = "md",
}) {
  const clamped = Math.max(0, Math.min(100, Math.round(value || 0)));
  const filledCount = Math.round(clamped / 10);
  const palette = getMetricPalette(clamped, theme);
  const activeClass = forceColor || palette.bar;
  const emptyClass =
    theme === "dark"
      ? "bg-[#332F2B]"
      : "bg-[#DFD9CD] border border-[#1E1C14]";

  const blockClass =
    size === "sm"
      ? "h-2.5 w-3 sm:w-3.5 rounded-[1px]"
      : "h-3 w-full rounded-[2px]";

  return (
    <div
      className={size === "sm" ? "flex items-center gap-1" : "grid grid-cols-10 gap-1"}
      aria-label={`${clamped} de 100`}
    >
      {Array.from({ length: 10 }, (_, index) => {
        const isFilled = index < filledCount;
        const borderLight =
          theme === "light" && isFilled ? "border border-[#1E1C14]" : "";
        return (
          <div
            key={index}
            className={`${blockClass} transition-colors duration-200 ${
              isFilled ? `${activeClass} ${borderLight}` : emptyClass
            }`}
          />
        );
      })}
    </div>
  );
}
