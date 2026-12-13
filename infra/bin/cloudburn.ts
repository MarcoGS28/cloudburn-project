import * as cdk from "aws-cdk-lib";
import { CloudBurnStack } from "../lib/cloudburn-stack";

const app = new cdk.App();

new CloudBurnStack(app, "CloudBurnStack", {
  env: {
    account: process.env.CDK_DEFAULT_ACCOUNT,
    region: process.env.CDK_DEFAULT_REGION ?? "us-east-2",
  },
});
