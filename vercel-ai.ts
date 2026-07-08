// Vercel AI SDK
import { createOpenAI } from '@ai-sdk/openai';

const gomixapi = createOpenAI({
  baseURL: 'https://api.gomixapi.com/v1',
  apiKey: 'sk-your-key-here',
});
