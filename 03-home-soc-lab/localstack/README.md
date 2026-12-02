# LocalStack (local AWS emulation)

Runs emulated AWS APIs in Docker at `http://localhost:4566`, so lab scripts and detection pipelines can be built without a real AWS account or cost.

## Setup

Requirements: Docker with Docker Compose, and the AWS CLI.

1. Create a free LocalStack account (Hobby plan, non-commercial use) and copy an auth token from the Auth Tokens page at https://app.localstack.cloud.
2. Copy `.env.example` to `.env` and paste the token. `.env` is gitignored.
3. Start LocalStack:

   ```bash
   docker compose up -d
   ```

4. Check that it is healthy:

   ```bash
   curl http://localhost:4566/_localstack/health
   ```

5. Smoke test with the AWS CLI. LocalStack accepts any credentials, so use dummy values:

   ```bash
   export AWS_ACCESS_KEY_ID=test AWS_SECRET_ACCESS_KEY=test AWS_DEFAULT_REGION=us-east-1
   aws --endpoint-url http://localhost:4566 s3 mb s3://soc-lab-logs
   aws --endpoint-url http://localhost:4566 s3 ls
   ```

6. Stop it:

   ```bash
   docker compose down
   ```

## What it covers in this lab

The free Hobby plan includes S3, IAM, CloudWatch Logs and CloudWatch Metrics. Use them to:

- Practice the AWS CLI and boto3 calls that attackers and defenders use.
- Build and test log pipelines, for example from CloudWatch Logs or S3 into Wazuh or Elastic, before pointing them at a real account.

## Limits

- **No CloudTrail and no GuardDuty on the free plan.** CloudTrail starts at the Ultimate plan, so cloud attack detection based on CloudTrail needs a real AWS account.
- **No IAM policy enforcement on the free plan.** Permission errors that would happen in real AWS do not happen here, so privilege-escalation scenarios cannot be tested realistically.
- No state persistence between restarts on the free plan.

For realistic cloud attack and detection practice, use a separate sandbox AWS account with a budget alarm (for example, CloudGoat scenarios), and destroy everything after each session.

## Notes

- The GitHub repository `localstack/localstack` was archived in March 2026. Current instructions are on https://docs.localstack.cloud.
- Image tags use calendar versions. `docker-compose.yml` pins `2026.11.1` (released 2026-11-27). To upgrade, check the release notes, change the tag, and run `docker compose pull`.
