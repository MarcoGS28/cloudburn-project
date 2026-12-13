import * as path from "path";
import * as cdk from "aws-cdk-lib";
import * as apigwv2 from "aws-cdk-lib/aws-apigatewayv2";
import * as integrations from "aws-cdk-lib/aws-apigatewayv2-integrations";
import * as dynamodb from "aws-cdk-lib/aws-dynamodb";
import * as lambda from "aws-cdk-lib/aws-lambda";
import * as logs from "aws-cdk-lib/aws-logs";
import { Construct } from "constructs";

export class CloudBurnStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);

    // Tabla bajo demanda para partidas, ranking diario y telemetria agregada.
    const runsTable = new dynamodb.Table(this, "CloudBurnRunsTable", {
      tableName: "CloudBurnRuns",
      partitionKey: { name: "pk", type: dynamodb.AttributeType.STRING },
      sortKey: { name: "sk", type: dynamodb.AttributeType.STRING },
      billingMode: dynamodb.BillingMode.PAY_PER_REQUEST,
      removalPolicy: cdk.RemovalPolicy.DESTROY,
    });

    // Retencion corta de logs para evitar almacenamiento innecesario.
    const gameLogGroup = new logs.LogGroup(this, "GameApiLogGroup", {
      retention: logs.RetentionDays.ONE_WEEK,
      removalPolicy: cdk.RemovalPolicy.DESTROY,
    });

    // Lambda principal del juego (Python 3.12 en arm64, 128 MB).
    const gameFunction = new lambda.Function(this, "GameApiFunction", {
      runtime: lambda.Runtime.PYTHON_3_12,
      architecture: lambda.Architecture.ARM_64,
      memorySize: 128,
      timeout: cdk.Duration.seconds(10),
      handler: "game_handler.lambda_handler",
      code: lambda.Code.fromAsset(path.join(__dirname, "../../backend")),
      logGroup: gameLogGroup,
      environment: {
        RUNS_TABLE_NAME: runsTable.tableName,
      },
    });

    // Permiso IAM minimo: solo lectura y escritura sobre la tabla CloudBurnRuns.
    runsTable.grantReadWriteData(gameFunction);

    // API HTTP publica para el frontend de CloudBurn.
    const httpApi = new apigwv2.HttpApi(this, "CloudBurnHttpApi", {
      apiName: "cloudburn-http-api",
      corsPreflight: {
        allowHeaders: ["Content-Type"],
        allowMethods: [
          apigwv2.CorsHttpMethod.GET,
          apigwv2.CorsHttpMethod.POST,
          apigwv2.CorsHttpMethod.OPTIONS,
        ],
        allowOrigins: ["*"],
      },
    });

    const gameIntegration = new integrations.HttpLambdaIntegration(
      "GameLambdaIntegration",
      gameFunction
    );

    httpApi.addRoutes({
      path: "/health",
      methods: [apigwv2.HttpMethod.GET],
      integration: gameIntegration,
    });

    httpApi.addRoutes({
      path: "/scenarios",
      methods: [apigwv2.HttpMethod.GET],
      integration: gameIntegration,
    });

    httpApi.addRoutes({
      path: "/runs",
      methods: [apigwv2.HttpMethod.POST],
      integration: gameIntegration,
    });

    httpApi.addRoutes({
      path: "/leaderboard",
      methods: [apigwv2.HttpMethod.GET],
      integration: gameIntegration,
    });

    httpApi.addRoutes({
      path: "/stats",
      methods: [apigwv2.HttpMethod.GET],
      integration: gameIntegration,
    });

    new cdk.CfnOutput(this, "ApiUrl", {
      value: httpApi.apiEndpoint,
      description: "URL base de la API HTTP de CloudBurn",
    });

    new cdk.CfnOutput(this, "RunsTableName", {
      value: runsTable.tableName,
      description: "Tabla DynamoDB de partidas y ranking",
    });

    new cdk.CfnOutput(this, "Region", {
      value: this.region,
      description: "Region donde se despliega el stack",
    });
  }
}
