#!/usr/bin/env node
// Project-level PreToolUse hook (registered in .claude/settings.json).
// Applies only when the caller is the game-designer subagent (hook input field
// `agent_type`); every other session/agent passes through unchanged.
// Blocks the designer's Write/Edit outside its allowed directories.
// Note: a `hooks:` block in the agent's own frontmatter did not fire for
// subagents in Claude Code 2.1.352 during testing, hence project-level registration.
// Exit 0 = allow, exit 2 = block (stderr is shown to the agent).
import { readFileSync } from "node:fs";
import path from "node:path";

const ALLOWED = [
  /^projects\/[^/]+\/[^/]+\.md$/, // top-level project docs (e.g. reports) — not code
  /^projects\/[^/]+\/design\//,
  /^projects\/[^/]+\/reviews\//,
  /^projects\/[^/]+\/research\//,
  /^projects\/_proposals\//,
  /^meetings\//,
  /^work-logs\/game-designer\//,
  /^\.claude\/agent-memory\/game-designer\//,
];

let input;
try {
  input = JSON.parse(readFileSync(0, "utf8"));
} catch {
  // Cannot tell who is calling: do not block every session; prompt rules still apply.
  console.error("designer-write-guard: invalid hook input; skipped.");
  process.exit(0);
}

if (input.agent_type !== "game-designer") process.exit(0);

const ti = input.tool_input || {};
const target = ti.file_path || ti.notebook_path || ti.path;
if (!target) process.exit(0);

const root = process.env.CLAUDE_PROJECT_DIR || input.cwd || process.cwd();
const abs = path.resolve(input.cwd || root, target);
const rel = path.relative(root, abs).split(path.sep).join("/");

if (rel.startsWith("..") || path.isAbsolute(rel)) {
  console.error(`차단됨: 게임 기획자는 저장소 밖 파일(${target})을 수정할 수 없습니다.`);
  process.exit(2);
}
if (ALLOWED.some((re) => re.test(rel))) process.exit(0);

console.error(
  `차단됨: 게임 기획자는 '${rel}'을(를) 수정할 수 없습니다.\n` +
  "허용 위치: projects/<프로젝트>/*.md(최상위 문서), projects/<프로젝트>/{design,reviews,research}/, projects/_proposals/, meetings/, " +
  "work-logs/game-designer/, .claude/agent-memory/game-designer/\n" +
  "범위 밖 변경이 필요하면 결과 보고에 변경 제안으로 적어 주세요."
);
process.exit(2);
