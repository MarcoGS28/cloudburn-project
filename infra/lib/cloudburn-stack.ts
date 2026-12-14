import * as path from "path";
import * as cdk from "aws-cdk-lib";
import * as apigwv2 from "aws-cdk-lib/aws-apigatewayv2";
import * as integrations from "aws-cdk-lib/aws-apigatewayv2-integrations";
import * as cloudfront from "aws-cdk-lib/aws-cloudfront";
import * as origins from "aws-cdk-lib/aws-cloudfront-origins";
import * as dynamodb from "aws-cdk-lib/aws-dynamodb";
import * as iam from "aws-cdk-lib/aws-iam";
import * as lambda from "aws-cdk-lib/aws-lambda";
import * as logs from "aws-cdk-lib/aws-logs";
import * as s3 from "aws-cdk-lib/aws-s3";
import * as s3deploy from "aws-cdk-lib/aws-s3-deployment";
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

    // Tabla cache bajo demanda para reutilizar respuestas de Amazon Bedrock a costo $0.
    const aiCacheTable = new dynamodb.Table(this, "CloudBurnAiCacheTable", {
      tableName: "CloudBurnAiCache",
      partitionKey: { name: "cacheKey", type: dynamodb.AttributeType.STRING },
      billingMode: dynamodb.BillingMode.PAY_PER_REQUEST,
      removalPolicy: cdk.RemovalPolicy.DESTROY,
    });

    // Retencion corta de logs (7 dias) para evitar almacenamiento innecesario.
    const gameLogGroup = new logs.LogGroup(this, "GameApiLogGroup", {
      retention: logs.RetentionDays.ONE_WEEK,
      removalPolicy: cdk.RemovalPolicy.DESTROY,
    });

    const aiLogGroup = new logs.LogGroup(this, "AiPostMortemLogGroup", {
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

    // Lambda dedicada al Post-Mortem IA (Bedrock Nova Lite + cache + respaldo).
    const bedrockModelId = "amazon.nova-lite-v1:0";
    const aiFunction = new lambda.Function(this, "AiPostMortemFunction", {
      runtime: lambda.Runtime.PYTHON_3_12,
      architecture: lambda.Architecture.ARM_64,
      memorySize: 128,
      timeout: cdk.Duration.seconds(15),
      handler: "ai_handler.lambda_handler",
      code: lambda.Code.fromAsset(path.join(__dirname, "../../backend")),
      logGroup: aiLogGroup,
      environment: {
        AI_CACHE_TABLE_NAME: aiCacheTable.tableName,
        BEDROCK_MODEL_ID: bedrockModelId,
      },
    });

    // Permisos IAM minimos separados por funcion.
    runsTable.grantReadWriteData(gameFunction);
    aiCacheTable.grantReadWriteData(aiFunction);
    aiFunction.addToRolePolicy(
      new iam.PolicyStatement({
        actions: ["bedrock:InvokeModel"],
        resources: [
          `arn:aws:bedrock:${this.region}::foundation-model/${bedrockModelId}`,
        ],
      })
    );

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

    const aiIntegration = new integrations.HttpLambdaIntegration(
      "AiLambdaIntegration",
      aiFunction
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

    httpApi.addRoutes({
      path: "/postmortem",
      methods: [apigwv2.HttpMethod.POST],
      integration: aiIntegration,
    });

    // Bucket privado de S3 para alojar los archivos estaticos del frontend React.
    const frontendBucket = new s3.Bucket(this, "FrontendBucket", {
      blockPublicAccess: s3.BlockPublicAccess.BLOCK_ALL,
      encryption: s3.BucketEncryption.S3_MANAGED,
      enforceSSL: true,
      removalPolicy: cdk.RemovalPolicy.DESTROY,
      autoDeleteObjects: true,
    });

    // Distribucion CloudFront con OAC (HTTPS automatico sin exponer el bucket S3).
    const distribution = new cloudfront.Distribution(this, "FrontendDistribution", {
      defaultBehavior: {
        origin: origins.S3BucketOrigin.withOriginAccessControl(frontendBucket),
        viewerProtocolPolicy: cloudfront.ViewerProtocolPolicy.REDIRECT_TO_HTTPS,
        cachePolicy: cloudfront.CachePolicy.CACHING_OPTIMIZED,
      },
      defaultRootObject: "index.html",
      priceClass: cloudfront.PriceClass.PRICE_CLASS_100,
      errorResponses: [
        {
          httpStatus: 403,
          responseHttpStatus: 200,
          responsePagePath: "/index.html",
          ttl: cdk.Duration.minutes(5),
        },
        {
          httpStatus: 404,
          responseHttpStatus: 200,
          responsePagePath: "/index.html",
          ttl: cdk.Duration.minutes(5),
        },
      ],
    });

    // Sube automaticamente el build de frontend/dist al bucket y refresca CloudFront.
    new s3deploy.BucketDeployment(this, "FrontendDeployment", {
      sources: [s3deploy.Source.asset(path.join(__dirname, "../../frontend/dist"))],
      destinationBucket: frontendBucket,
      distribution,
      distributionPaths: ["/*"],
    });

    new cdk.CfnOutput(this, "ApiUrl", {
      value: httpApi.apiEndpoint,
      description: "URL base de la API HTTP de CloudBurn",
    });

    new cdk.CfnOutput(this, "FrontendUrl", {
      value: `https://${distribution.distributionDomainName}`,
      description: "URL publica HTTPS del juego en CloudFront",
    });

    new cdk.CfnOutput(this, "RunsTableName", {
      value: runsTable.tableName,
      description: "Tabla DynamoDB de partidas y ranking",
    });

    new cdk.CfnOutput(this, "AiCacheTableName", {
      value: aiCacheTable.tableName,
      description: "Tabla DynamoDB de cache para respuestas de Amazon Bedrock",
    });

    new cdk.CfnOutput(this, "Region", {
      value: this.region,
      description: "Region donde se despliega el stack",
    });
  }
}
