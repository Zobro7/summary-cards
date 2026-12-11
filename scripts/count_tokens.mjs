#!/usr/bin/env node
// Count tokens in files with Anthropic's open-source tokenizer.
// Usage: npm install && node scripts/count_tokens.mjs <file> [file...]
// Estimate only: built for older Claude models. For exact counts on a current
// model, use the Messages API token counting endpoint.
import { countTokens } from '@anthropic-ai/tokenizer';
import fs from 'node:fs';
for (const f of process.argv.slice(2)) {
  const text = fs.readFileSync(f, 'utf8');
  console.log(`${String(countTokens(text)).padStart(6)}  ${f}`);
}
