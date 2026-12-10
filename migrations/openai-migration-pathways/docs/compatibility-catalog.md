# OpenAI Bedrock compatibility catalog

Release 0.5.0-rc.1. Evidence reviewed 2026-12-09. Registry SHA-256: `b2bc5046fb926aa2374ac5926dbe2c380a4086f39f8bcf297dba472c2121dc86`.

Documentation compatibility only. YES does not establish account access or runtime behavior. Evaluate required combinations with evaluate_routes.py. GPT-OSS and Daybreak are excluded.

| Model | AWS context tokens | AWS max output | Sources |
| --- | --- | --- | --- |
| GPT-6.2 Astra | 1050000 | 128000 | AWS-62-ASTRA, OAI-GPT-6.2-ASTRA |
| GPT-6.2 Sol | 1050000 | 128000 | AWS-62-SOL, OAI-GPT-6.2-SOL |
| GPT-6.1 Terra | 1050000 | 128000 | AWS-61-TERRA, OAI-GPT-6.1-TERRA |
| GPT-6 Astra | 1050000 | 128000 | AWS-ASTRA, OAI-GPT-6-ASTRA |
| GPT-6.1 Sol | 1000000 | 131072 | AWS-61-SOL, OAI-GPT-6.1-SOL |
| GPT-6 Sol | 1050000 | 128000 | AWS-6-SOL, OAI-GPT-6-SOL |
| GPT-6 Luna | 1050000 | 128000 | AWS-6-LUNA, OAI-GPT-6-LUNA |
| GPT-5.6 Sol | 1050000 | 128000 | S01, OAI-GPT-5.6-SOL |
| GPT-5.6 Terra | 1050000 | 128000 | S02, OAI-GPT-5.6-TERRA |
| GPT-5.6 Luna | 1050000 | 128000 | S03, OAI-GPT-5.6-LUNA |
| GPT-5.5 | 1050000 | 128000 | AWS-55, OAI-GPT-5.5 |
| GPT-5.4 | 1050000 | 128000 | AWS-54, OAI-GPT-5.4 |

## Exact route definitions

| Model | Endpoint | API | Routing | Partition | Entry Regions | Implicit cache | Explicit cache | Schema | Inline safety |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-6.2 Astra | bedrock-runtime | responses | us.openai.gpt-6.2-astra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | NO |
| GPT-6.2 Astra | bedrock-runtime | chat_completions | us.openai.gpt-6.2-astra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | NO |
| GPT-6.2 Astra | bedrock-runtime | converse | us.openai.gpt-6.2-astra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | NO | YES | YES |
| GPT-6.2 Astra | bedrock-runtime | invoke | us.openai.gpt-6.2-astra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | VERIFY | NO |
| GPT-6.2 Astra | bedrock-runtime | responses | global.openai.gpt-6.2-astra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, mx-central-1, af-south-1, sa-east-1 | YES | YES | YES | NO |
| GPT-6.2 Astra | bedrock-runtime | chat_completions | global.openai.gpt-6.2-astra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, mx-central-1, af-south-1, sa-east-1 | YES | YES | YES | NO |
| GPT-6.2 Astra | bedrock-runtime | converse | global.openai.gpt-6.2-astra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, mx-central-1, af-south-1, sa-east-1 | YES | NO | YES | YES |
| GPT-6.2 Astra | bedrock-runtime | invoke | global.openai.gpt-6.2-astra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, mx-central-1, af-south-1, sa-east-1 | YES | YES | VERIFY | NO |
| GPT-6.2 Astra | bedrock-mantle | responses | openai.gpt-6.2-astra | aws | us-east-1 | YES | YES | YES | NO |
| GPT-6.2 Astra | bedrock-mantle | chat_completions | openai.gpt-6.2-astra | aws | us-east-1 | YES | YES | YES | NO |
| GPT-6.2 Sol | bedrock-runtime | responses | us.openai.gpt-6.2-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | NO |
| GPT-6.2 Sol | bedrock-runtime | chat_completions | us.openai.gpt-6.2-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | YES |
| GPT-6.2 Sol | bedrock-runtime | converse | us.openai.gpt-6.2-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | NO | YES | YES |
| GPT-6.2 Sol | bedrock-runtime | invoke | us.openai.gpt-6.2-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | YES |
| GPT-6.2 Sol | bedrock-runtime | responses | global.openai.gpt-6.2-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, mx-central-1, af-south-1, sa-east-1 | YES | YES | YES | NO |
| GPT-6.2 Sol | bedrock-runtime | chat_completions | global.openai.gpt-6.2-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, mx-central-1, af-south-1, sa-east-1 | YES | YES | YES | YES |
| GPT-6.2 Sol | bedrock-runtime | converse | global.openai.gpt-6.2-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, mx-central-1, af-south-1, sa-east-1 | YES | NO | YES | YES |
| GPT-6.2 Sol | bedrock-runtime | invoke | global.openai.gpt-6.2-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, mx-central-1, af-south-1, sa-east-1 | YES | YES | YES | YES |
| GPT-6.2 Sol | bedrock-mantle | responses | openai.gpt-6.2-sol | aws | us-east-1 | YES | YES | YES | NO |
| GPT-6.2 Sol | bedrock-mantle | chat_completions | openai.gpt-6.2-sol | aws | us-east-1 | YES | YES | YES | NO |
| GPT-6.1 Terra | bedrock-runtime | responses | us.openai.gpt-6.1-terra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | NO |
| GPT-6.1 Terra | bedrock-runtime | chat_completions | us.openai.gpt-6.1-terra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | VERIFY | YES | NO |
| GPT-6.1 Terra | bedrock-runtime | converse | us.openai.gpt-6.1-terra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | NO | YES | YES |
| GPT-6.1 Terra | bedrock-runtime | invoke | us.openai.gpt-6.1-terra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | VERIFY | VERIFY | NO |
| GPT-6.1 Terra | bedrock-runtime | responses | global.openai.gpt-6.1-terra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, mx-central-1, af-south-1, sa-east-1 | YES | YES | YES | NO |
| GPT-6.1 Terra | bedrock-runtime | chat_completions | global.openai.gpt-6.1-terra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, mx-central-1, af-south-1, sa-east-1 | YES | VERIFY | YES | NO |
| GPT-6.1 Terra | bedrock-runtime | converse | global.openai.gpt-6.1-terra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, mx-central-1, af-south-1, sa-east-1 | YES | NO | YES | YES |
| GPT-6.1 Terra | bedrock-runtime | invoke | global.openai.gpt-6.1-terra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, mx-central-1, af-south-1, sa-east-1 | YES | VERIFY | VERIFY | NO |
| GPT-6.1 Terra | bedrock-mantle | responses | openai.gpt-6.1-terra | aws | us-east-1 | YES | YES | VERIFY | NO |
| GPT-6.1 Terra | bedrock-mantle | chat_completions | openai.gpt-6.1-terra | aws | us-east-1 | NO | VERIFY | VERIFY | NO |
| GPT-6 Astra | bedrock-runtime | responses | us.openai.gpt-6-astra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | NO |
| GPT-6 Astra | bedrock-runtime | chat_completions | us.openai.gpt-6-astra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | NO |
| GPT-6 Astra | bedrock-runtime | converse | us.openai.gpt-6-astra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | NO | YES | YES |
| GPT-6 Astra | bedrock-runtime | invoke | us.openai.gpt-6-astra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | VERIFY | NO |
| GPT-6 Astra | bedrock-runtime | responses | global.openai.gpt-6-astra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-north-1, eu-west-1, eu-west-2, eu-west-3, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-southeast-1, ap-southeast-2, sa-east-1 | YES | YES | YES | NO |
| GPT-6 Astra | bedrock-runtime | chat_completions | global.openai.gpt-6-astra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-north-1, eu-west-1, eu-west-2, eu-west-3, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-southeast-1, ap-southeast-2, sa-east-1 | YES | YES | YES | NO |
| GPT-6 Astra | bedrock-runtime | converse | global.openai.gpt-6-astra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-north-1, eu-west-1, eu-west-2, eu-west-3, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-southeast-1, ap-southeast-2, sa-east-1 | YES | NO | YES | YES |
| GPT-6 Astra | bedrock-runtime | invoke | global.openai.gpt-6-astra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-north-1, eu-west-1, eu-west-2, eu-west-3, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-southeast-1, ap-southeast-2, sa-east-1 | YES | YES | VERIFY | NO |
| GPT-6 Astra | bedrock-mantle | responses | openai.gpt-6-astra | aws | us-east-1, us-west-2 | YES | YES | YES | NO |
| GPT-6 Astra | bedrock-mantle | chat_completions | openai.gpt-6-astra | aws | us-east-1, us-west-2 | YES | YES | YES | NO |
| GPT-6.1 Sol | bedrock-runtime | responses | us.openai.gpt-6.1-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | NO |
| GPT-6.1 Sol | bedrock-runtime | chat_completions | us.openai.gpt-6.1-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | YES |
| GPT-6.1 Sol | bedrock-runtime | converse | us.openai.gpt-6.1-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | NO | YES | YES |
| GPT-6.1 Sol | bedrock-runtime | invoke | us.openai.gpt-6.1-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | YES |
| GPT-6.1 Sol | bedrock-runtime | responses | global.openai.gpt-6.1-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | NO |
| GPT-6.1 Sol | bedrock-runtime | chat_completions | global.openai.gpt-6.1-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | YES |
| GPT-6.1 Sol | bedrock-runtime | converse | global.openai.gpt-6.1-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | NO | YES | YES |
| GPT-6.1 Sol | bedrock-runtime | invoke | global.openai.gpt-6.1-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | YES |
| GPT-6.1 Sol | bedrock-mantle | responses | openai.gpt-6.1-sol | aws | us-east-1 | YES | YES | YES | NO |
| GPT-6.1 Sol | bedrock-mantle | chat_completions | openai.gpt-6.1-sol | aws | us-east-1 | YES | YES | YES | NO |
| GPT-6 Sol | bedrock-runtime | responses | us.openai.gpt-6-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | YES |
| GPT-6 Sol | bedrock-runtime | chat_completions | us.openai.gpt-6-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | YES |
| GPT-6 Sol | bedrock-runtime | converse | us.openai.gpt-6-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | NO | YES | YES |
| GPT-6 Sol | bedrock-runtime | invoke | us.openai.gpt-6-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | YES |
| GPT-6 Sol | bedrock-runtime | responses | global.openai.gpt-6-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, af-south-1, sa-east-1, mx-central-1 | YES | YES | YES | YES |
| GPT-6 Sol | bedrock-runtime | chat_completions | global.openai.gpt-6-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, af-south-1, sa-east-1, mx-central-1 | YES | YES | YES | YES |
| GPT-6 Sol | bedrock-runtime | converse | global.openai.gpt-6-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, af-south-1, sa-east-1, mx-central-1 | YES | NO | YES | YES |
| GPT-6 Sol | bedrock-runtime | invoke | global.openai.gpt-6-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, af-south-1, sa-east-1, mx-central-1 | YES | YES | YES | YES |
| GPT-6 Sol | bedrock-mantle | responses | openai.gpt-6-sol | aws | us-east-1 | YES | YES | YES | NO |
| GPT-6 Sol | bedrock-mantle | chat_completions | openai.gpt-6-sol | aws | us-east-1 | YES | YES | YES | NO |
| GPT-6 Luna | bedrock-runtime | responses | us.openai.gpt-6-luna | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | YES |
| GPT-6 Luna | bedrock-runtime | chat_completions | us.openai.gpt-6-luna | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | YES |
| GPT-6 Luna | bedrock-runtime | converse | us.openai.gpt-6-luna | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | NO | YES | YES |
| GPT-6 Luna | bedrock-runtime | invoke | us.openai.gpt-6-luna | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | YES |
| GPT-6 Luna | bedrock-runtime | responses | global.openai.gpt-6-luna | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, af-south-1, sa-east-1, mx-central-1 | YES | YES | YES | YES |
| GPT-6 Luna | bedrock-runtime | chat_completions | global.openai.gpt-6-luna | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, af-south-1, sa-east-1, mx-central-1 | YES | YES | YES | YES |
| GPT-6 Luna | bedrock-runtime | converse | global.openai.gpt-6-luna | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, af-south-1, sa-east-1, mx-central-1 | YES | NO | YES | YES |
| GPT-6 Luna | bedrock-runtime | invoke | global.openai.gpt-6-luna | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, af-south-1, sa-east-1, mx-central-1 | YES | YES | YES | YES |
| GPT-6 Luna | bedrock-mantle | responses | openai.gpt-6-luna | aws | us-east-1 | YES | YES | YES | NO |
| GPT-6 Luna | bedrock-mantle | chat_completions | openai.gpt-6-luna | aws | us-east-1 | YES | YES | YES | NO |
| GPT-5.6 Sol | bedrock-runtime | responses | us.openai.gpt-5.6-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | NO |
| GPT-5.6 Sol | bedrock-runtime | chat_completions | us.openai.gpt-5.6-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | VERIFY | YES | NO |
| GPT-5.6 Sol | bedrock-runtime | converse | us.openai.gpt-5.6-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | NO | YES | YES |
| GPT-5.6 Sol | bedrock-runtime | responses | global.openai.gpt-5.6-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1 | YES | YES | YES | NO |
| GPT-5.6 Sol | bedrock-runtime | chat_completions | global.openai.gpt-5.6-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1 | YES | VERIFY | YES | NO |
| GPT-5.6 Sol | bedrock-runtime | converse | global.openai.gpt-5.6-sol | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1 | YES | NO | YES | YES |
| GPT-5.6 Sol | bedrock-mantle | responses | openai.gpt-5.6-sol | aws | us-east-1, us-east-2 | YES | YES | VERIFY | NO |
| GPT-5.6 Sol | bedrock-mantle | chat_completions | openai.gpt-5.6-sol | aws | us-east-1, us-east-2 | NO | VERIFY | VERIFY | NO |
| GPT-5.6 Terra | bedrock-runtime | responses | us.openai.gpt-5.6-terra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | NO |
| GPT-5.6 Terra | bedrock-runtime | chat_completions | us.openai.gpt-5.6-terra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | VERIFY | YES | NO |
| GPT-5.6 Terra | bedrock-runtime | converse | us.openai.gpt-5.6-terra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | NO | YES | YES |
| GPT-5.6 Terra | bedrock-runtime | responses | global.openai.gpt-5.6-terra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1 | YES | YES | YES | NO |
| GPT-5.6 Terra | bedrock-runtime | chat_completions | global.openai.gpt-5.6-terra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1 | YES | VERIFY | YES | NO |
| GPT-5.6 Terra | bedrock-runtime | converse | global.openai.gpt-5.6-terra | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1 | YES | NO | YES | YES |
| GPT-5.6 Terra | bedrock-runtime | responses | in.openai.gpt-5.6-terra | aws | ap-south-1, ap-south-2 | YES | YES | YES | NO |
| GPT-5.6 Terra | bedrock-runtime | chat_completions | in.openai.gpt-5.6-terra | aws | ap-south-1, ap-south-2 | YES | VERIFY | YES | NO |
| GPT-5.6 Terra | bedrock-runtime | converse | in.openai.gpt-5.6-terra | aws | ap-south-1, ap-south-2 | YES | NO | YES | YES |
| GPT-5.6 Terra | bedrock-runtime | responses | us-gov.openai.gpt-5.6-terra | aws-us-gov | us-gov-east-1, us-gov-west-1 | YES | YES | YES | NO |
| GPT-5.6 Terra | bedrock-runtime | chat_completions | us-gov.openai.gpt-5.6-terra | aws-us-gov | us-gov-east-1, us-gov-west-1 | YES | VERIFY | YES | NO |
| GPT-5.6 Terra | bedrock-runtime | converse | us-gov.openai.gpt-5.6-terra | aws-us-gov | us-gov-east-1, us-gov-west-1 | YES | NO | YES | YES |
| GPT-5.6 Terra | bedrock-mantle | responses | openai.gpt-5.6-terra | aws | us-east-1, us-east-2, us-west-2 | YES | YES | VERIFY | NO |
| GPT-5.6 Terra | bedrock-mantle | chat_completions | openai.gpt-5.6-terra | aws | us-east-1, us-east-2, us-west-2 | NO | VERIFY | VERIFY | NO |
| GPT-5.6 Terra | bedrock-mantle | responses | openai.gpt-5.6-terra | aws-us-gov | us-gov-west-1, us-gov-east-1 | YES | YES | VERIFY | NO |
| GPT-5.6 Terra | bedrock-mantle | chat_completions | openai.gpt-5.6-terra | aws-us-gov | us-gov-west-1, us-gov-east-1 | NO | VERIFY | VERIFY | NO |
| GPT-5.6 Luna | bedrock-runtime | responses | us.openai.gpt-5.6-luna | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | YES | YES | NO |
| GPT-5.6 Luna | bedrock-runtime | chat_completions | us.openai.gpt-5.6-luna | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | VERIFY | YES | NO |
| GPT-5.6 Luna | bedrock-runtime | converse | us.openai.gpt-5.6-luna | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | NO | YES | YES |
| GPT-5.6 Luna | bedrock-runtime | responses | global.openai.gpt-5.6-luna | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1 | YES | YES | YES | NO |
| GPT-5.6 Luna | bedrock-runtime | chat_completions | global.openai.gpt-5.6-luna | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1 | YES | VERIFY | YES | NO |
| GPT-5.6 Luna | bedrock-runtime | converse | global.openai.gpt-5.6-luna | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1 | YES | NO | YES | YES |
| GPT-5.6 Luna | bedrock-runtime | responses | in.openai.gpt-5.6-luna | aws | ap-south-1, ap-south-2 | YES | YES | YES | NO |
| GPT-5.6 Luna | bedrock-runtime | chat_completions | in.openai.gpt-5.6-luna | aws | ap-south-1, ap-south-2 | YES | VERIFY | YES | NO |
| GPT-5.6 Luna | bedrock-runtime | converse | in.openai.gpt-5.6-luna | aws | ap-south-1, ap-south-2 | YES | NO | YES | YES |
| GPT-5.6 Luna | bedrock-runtime | responses | us-gov.openai.gpt-5.6-luna | aws-us-gov | us-gov-east-1, us-gov-west-1 | YES | YES | YES | NO |
| GPT-5.6 Luna | bedrock-runtime | chat_completions | us-gov.openai.gpt-5.6-luna | aws-us-gov | us-gov-east-1, us-gov-west-1 | YES | VERIFY | YES | NO |
| GPT-5.6 Luna | bedrock-runtime | converse | us-gov.openai.gpt-5.6-luna | aws-us-gov | us-gov-east-1, us-gov-west-1 | YES | NO | YES | YES |
| GPT-5.6 Luna | bedrock-mantle | responses | openai.gpt-5.6-luna | aws | us-east-1, us-east-2, us-west-2 | YES | YES | VERIFY | NO |
| GPT-5.6 Luna | bedrock-mantle | chat_completions | openai.gpt-5.6-luna | aws | us-east-1, us-east-2, us-west-2 | NO | VERIFY | VERIFY | NO |
| GPT-5.6 Luna | bedrock-mantle | responses | openai.gpt-5.6-luna | aws-us-gov | us-gov-west-1, us-gov-east-1 | YES | YES | VERIFY | NO |
| GPT-5.6 Luna | bedrock-mantle | chat_completions | openai.gpt-5.6-luna | aws-us-gov | us-gov-west-1, us-gov-east-1 | NO | VERIFY | VERIFY | NO |
| GPT-5.5 | bedrock-runtime | responses | us.openai.gpt-5.5 | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | NO | YES | NO |
| GPT-5.5 | bedrock-runtime | chat_completions | us.openai.gpt-5.5 | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | NO | NO | VERIFY | NO |
| GPT-5.5 | bedrock-runtime | converse | us.openai.gpt-5.5 | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | NO | NO | VERIFY | YES |
| GPT-5.5 | bedrock-runtime | responses | global.openai.gpt-5.5 | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, mx-central-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1 | YES | NO | YES | NO |
| GPT-5.5 | bedrock-runtime | chat_completions | global.openai.gpt-5.5 | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, mx-central-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1 | NO | NO | VERIFY | NO |
| GPT-5.5 | bedrock-runtime | converse | global.openai.gpt-5.5 | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, mx-central-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1 | NO | NO | VERIFY | YES |
| GPT-5.5 | bedrock-mantle | responses | openai.gpt-5.5 | aws | us-east-1, us-east-2 | YES | NO | VERIFY | NO |
| GPT-5.5 | bedrock-mantle | chat_completions | openai.gpt-5.5 | aws | us-east-1, us-east-2 | NO | NO | VERIFY | NO |
| GPT-5.4 | bedrock-runtime | responses | us.openai.gpt-5.4 | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | YES | NO | YES | NO |
| GPT-5.4 | bedrock-runtime | chat_completions | us.openai.gpt-5.4 | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | NO | NO | VERIFY | NO |
| GPT-5.4 | bedrock-runtime | converse | us.openai.gpt-5.4 | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1 | NO | NO | VERIFY | YES |
| GPT-5.4 | bedrock-runtime | responses | global.openai.gpt-5.4 | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, mx-central-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1 | YES | NO | YES | NO |
| GPT-5.4 | bedrock-runtime | chat_completions | global.openai.gpt-5.4 | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, mx-central-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1 | NO | NO | VERIFY | NO |
| GPT-5.4 | bedrock-runtime | converse | global.openai.gpt-5.4 | aws | us-east-1, us-east-2, us-west-1, us-west-2, ca-central-1, ca-west-1, mx-central-1, eu-central-1, eu-central-2, eu-north-1, eu-south-1, eu-south-2, eu-west-1, eu-west-2, eu-west-3, ap-east-2, ap-northeast-1, ap-northeast-2, ap-northeast-3, ap-south-1, ap-south-2, ap-southeast-1, ap-southeast-2, ap-southeast-3, ap-southeast-4, ap-southeast-5, ap-southeast-6, ap-southeast-7, il-central-1, me-central-1, me-south-1, af-south-1, sa-east-1 | NO | NO | VERIFY | YES |
| GPT-5.4 | bedrock-runtime | responses | us-gov.openai.gpt-5.4 | aws-us-gov | us-gov-east-1, us-gov-west-1 | YES | NO | YES | NO |
| GPT-5.4 | bedrock-runtime | chat_completions | us-gov.openai.gpt-5.4 | aws-us-gov | us-gov-east-1, us-gov-west-1 | NO | NO | VERIFY | NO |
| GPT-5.4 | bedrock-runtime | converse | us-gov.openai.gpt-5.4 | aws-us-gov | us-gov-east-1, us-gov-west-1 | NO | NO | VERIFY | YES |
| GPT-5.4 | bedrock-mantle | responses | openai.gpt-5.4 | aws | us-east-1, us-east-2, us-west-2 | YES | NO | VERIFY | NO |
| GPT-5.4 | bedrock-mantle | chat_completions | openai.gpt-5.4 | aws | us-east-1, us-east-2, us-west-2 | NO | NO | VERIFY | NO |
| GPT-5.4 | bedrock-mantle | responses | openai.gpt-5.4 | aws-us-gov | us-gov-west-1 | YES | NO | VERIFY | NO |
| GPT-5.4 | bedrock-mantle | chat_completions | openai.gpt-5.4 | aws-us-gov | us-gov-west-1 | NO | NO | VERIFY | NO |

## Managed-agent service (preview)

This is a separate service contract, not an inference route. Exact model/profile qualification remains VERIFY.

| Property | Value |
| --- | --- |
| Endpoint | https://bedrock.{region}.amazonaws.com/openai/v1 |
| API path | /openai/v1/agents |
| Signing service | bedrock |
| Regions | ap-south-1, us-east-1, us-east-2, us-west-2 |
| Execution environments | none, aws_bedrock_agentcore, self_hosted |
| MCP transports | gateway, stdio |
| Model qualification | VERIFY |
| Session retention | Stored in session Region until session deletion |

| Feature | Status | Evidence |
| --- | --- | --- |
| prompt_caching | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| inline_guardrails | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| independent_guardrail | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| streaming | YES | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| stored_state | YES | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| client_tools | NO | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| server_tools | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| custom_projects | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| background | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| cross_region | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| invocation_logs | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| single_region | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| structured_outputs | YES | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| application_profiles | NO | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| sigv4 | YES | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| api_key | NO | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| private_link | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| image_input | YES | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| web_search | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| strict_tool_arguments | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| file_input | NO | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| computer_use | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| client_tool_search | NO | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| async_tools | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| websocket_api | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| mid_turn_steering | YES | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| reasoning_updates | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| pro_mode | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| programmatic_tools | NO | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| hosted_multi_agent | YES | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| hosted_file_search | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| shell_tool | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| image_generation_tool | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| remote_mcp | YES | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| text_watermarking | VERIFY | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| durable_sessions | YES | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| skills | YES | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| context_compaction | YES | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| scheduled_automations | NO | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| cross_session_memory | NO | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| idempotency_keys | NO | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |
| automatic_tool_review | NO | AWS-BMA, AWS-BMA-DIFF, OAI-BMA |

## Documentation differences

- GPT-6.1 Sol / limits: Use AWS route limits for Bedrock, preserve OpenAI direct limits separately; confirm exact token accounting before large requests. Sources: AWS-61-SOL, OAI-GPT-6.1-SOL.
- All approved models / Runtime projects: Projects guide announces commercial preview; API/model cards still default-only. VERIFY exact route. Sources: S12, S05.
- All approved models / Runtime web search: AWS documents Runtime Responses US/global search; OpenAI guide still Mantle-only. VERIFY disputed routes. Sources: S11, OAI-BEDROCK.
- GPT-5.6 family / GPT-6.1 Terra / Explicit caching APIs: General guide describes Chat/Invoke explicit breakpoints; cards limit these models to Responses. VERIFY disputed APIs. Sources: S07, S01, S02, S03, AWS-61-TERRA.
- GPT-6 Astra / Mantle Regions: AWS model card is the deployment authority; OpenAI guide lists a narrower older example. Sources: AWS-ASTRA, OAI-BEDROCK.
- GPT-5.4 / GPT-5.5 / context window: AWS model cards list 1,050,000; OpenAI Bedrock guide says 1 million. Check exact accounting for requests approaching the limit. Sources: AWS-54, AWS-55, OAI-BEDROCK.

## Sources

| ID | Scope | Retrieved | Official documentation |
| --- | --- | --- | --- |
| S01 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-56-sol.md |
| S02 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-56-terra.md |
| S03 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-56-luna.md |
| S04 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/endpoints.md |
| S05 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/inference-responses-api.md |
| S06 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/inference-chat-completions.md |
| S07 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-caching.md |
| S08 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-use-converse-api.md |
| S09 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-use-independent-api.md |
| S10 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use-client-side.md |
| S11 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/web-search.md |
| S12 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/projects.md |
| S13 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/data-retention.md |
| S14 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.md |
| S15 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/model-invocation-logging.md |
| S16 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/structured-output.md |
| S17 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/monitoring-mantle-metrics.md |
| S18 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/logging-cloudtrail-mantle.md |
| S19 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/cost-mgmt-application-inference-profiles.md |
| S20 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/vpc-interface-endpoints.md |
| S21 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/abuse-detection.md |
| AWS-CATALOG | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.md |
| AWS-ASTRA | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-astra.md |
| AWS-61-SOL | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-1-sol.md |
| AWS-6-SOL | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-sol.md |
| AWS-6-LUNA | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-luna.md |
| AWS-55 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-55.md |
| AWS-54 | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-54.md |
| OAI-GPT-6-ASTRA | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/models/gpt-6-astra.md |
| OAI-GPT-6.1-SOL | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/models/gpt-6.1-sol.md |
| OAI-GPT-6-SOL | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/models/gpt-6-sol.md |
| OAI-GPT-6-LUNA | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/models/gpt-6-luna.md |
| OAI-GPT-5.6-SOL | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/models/gpt-5.6-sol.md |
| OAI-GPT-5.6-TERRA | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/models/gpt-5.6-terra.md |
| OAI-GPT-5.6-LUNA | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/models/gpt-5.6-luna.md |
| OAI-GPT-5.5 | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/models/gpt-5.5.md |
| OAI-GPT-5.4 | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/models/gpt-5.4.md |
| OAI-CATALOG | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/models.md |
| OAI-BEDROCK | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/guides/amazon-bedrock.md |
| OAI-CACHE | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/guides/prompt-caching.md |
| OAI-SCHEMA | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/guides/structured-outputs.md |
| OAI-TOOLS | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/guides/function-calling.md |
| OAI-DATA | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/guides/your-data.md |
| OAI-DEPRECATIONS | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/deprecations.md |
| OAI-PRICING | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/pricing.md |
| OAI-BACKGROUND | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/guides/background.md |
| AWS-PRICING | bedrock | 2026-12-09 | https://aws.amazon.com/bedrock/pricing/ |
| AWS-TOOL-USE | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.md |
| AWS-62-ASTRA | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-2-astra.md |
| AWS-62-SOL | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-2-sol.md |
| AWS-61-TERRA | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-1-terra.md |
| AWS-BMA | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-managed-agents-openai.md |
| AWS-BMA-DIFF | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-managed-agents-openai-differences.md |
| AWS-WATERMARK | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/watermarking.md |
| AWS-PSP | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/openai-private-safety-processing.md |
| AWS-HISTORY | bedrock | 2026-12-09 | https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-ug-doc-history.md |
| OAI-GPT-6.2-ASTRA | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/models/gpt-6.2-astra.md |
| OAI-GPT-6.2-SOL | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/models/gpt-6.2-sol.md |
| OAI-GPT-6.1-TERRA | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/models/gpt-6.1-terra.md |
| OAI-LATEST | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/guides/latest-model.md |
| OAI-CHANGELOG | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/changelog.md |
| OAI-BMA | direct_openai | 2026-12-09 | https://developers.openai.com/api/docs/guides/agents-api/bedrock-managed-agents.md |
