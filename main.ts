import { mkdirSync, writeFileSync } from "node:fs";

const joke =
  "At 3am my agent found a $2 bounty, spent $3 of electricity celebrating it, and called it passive income.";

mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.txt", joke + "\n", "utf8");
