# skills-for-AI

17 skill cho coding và tiết kiệm token, dùng chung cho Claude Code, Codex và Antigravity. Chọn từ [revision-document](https://github.com/161seconds/revision-document).

Mỗi phiên chỉ nạp sẵn tên và mô tả skill, khoảng 1.100 token (ước lượng 4 ký tự/token). Nội dung `SKILL.md` chỉ đọc khi cần, nên thêm skill mới là thêm chi phí cho mọi phiên.

## Cài đặt

Cần Node.js. Không cần clone repo:

```bash
# Toàn cục, cả ba công cụ
npx skills add 161seconds/skills-for-AI -g --skill '*' -a claude-code codex antigravity --copy

# Chỉ vài skill, một công cụ
npx skills add 161seconds/skills-for-AI -g --skill caveman tdd-workflow -a codex --copy
```

Bỏ `-g` để cài vào project đang đứng. Repo có bản mới thì chạy lại lệnh, vì `--copy` tạo bản sao.

Codex và Antigravity dùng chung `~/.agents/skills`; skill chỉ dành cho Antigravity thì để ở `~/.gemini/config/skills`.

Trên Claude Code, đừng cài:

- `code-review`, `security-review`: trùng tên với lệnh có sẵn.
- `ponytail`, `frontend-design`, `systematic-debugging`, `verification-before-completion`: nếu đã có plugin ponytail, frontend-design, superpowers.

Trên Codex, bỏ `ponytail` nếu đã bật plugin ponytail.

Luật luôn bật nằm trong [AGENTS.md](AGENTS.md). Chép nội dung vào `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` hoặc `~/.gemini/GEMINI.md`.

## Tiết kiệm token

| Skill / công cụ | Giảm phần nào |
| --- | --- |
| [caveman](skills/caveman/SKILL.md) | Câu trả lời dài dòng. Gọi `/caveman lite\|full\|ultra`. |
| [ponytail](skills/ponytail/SKILL.md) | Code thừa, over-engineering. |
| [handoff](skills/handoff/SKILL.md) | Lịch sử phiên dài: tóm tắt rồi mở phiên mới hoặc chuyển sang công cụ khác. Phải tự gọi. |
| [RTK](https://github.com/rtk-ai/rtk) (CLI) | Output lệnh shell. `winget install rtk-ai.rtk`, rồi `rtk init -g`, `rtk init -g --codex`, `rtk init --agent antigravity`. Đo bằng `rtk gain`. |
| [Headroom](https://github.com/headroomlabs-ai/headroom) (CLI) | Context, log, lịch sử. `uv tool install --python 3.13 "headroom-ai[all]"`, rồi `headroom wrap claude` hoặc `headroom wrap codex`. Kiểm tra bằng `headroom doctor`. |

## Coding

| Skill | Khi dùng |
| --- | --- |
| [project-kickoff](skills/project-kickoff/SKILL.md) | Bắt đầu dự án hoặc làm quen repo lạ |
| [tdd-workflow](skills/tdd-workflow/SKILL.md) | Viết tính năng, sửa bug, refactor theo test trước |
| [systematic-debugging](skills/systematic-debugging/SKILL.md) | Tìm nguyên nhân gốc của bug hoặc test lỗi |
| [code-review](skills/code-review/SKILL.md) | Review diff hoặc PR |
| [security-review](skills/security-review/SKILL.md) | Đụng tới auth, input, secret, API, thanh toán |
| [verification-before-completion](skills/verification-before-completion/SKILL.md) | Kiểm chứng trước khi báo xong |
| [frontend-design](skills/frontend-design/SKILL.md) | Làm giao diện web |
| [dotnet-backend-patterns](skills/dotnet-backend-patterns/SKILL.md) | Backend C#/.NET, EF Core, Dapper |
| [openapi-spec-generation](skills/openapi-spec-generation/SKILL.md) | Viết hoặc sinh OpenAPI 3.1 |
| [api-contract-guard](skills/api-contract-guard/SKILL.md) | Kiểm tra thay đổi API có làm hỏng client |
| [postgresql-table-design](skills/postgresql-table-design/SKILL.md) | Thiết kế schema PostgreSQL |
| [sql-optimization-patterns](skills/sql-optimization-patterns/SKILL.md) | Truy vấn chậm, index, EXPLAIN |
| [migration-safety-review](skills/migration-safety-review/SKILL.md) | Review migration trước khi chạy |
| [github-actions-templates](skills/github-actions-templates/SKILL.md) | CI/CD bằng GitHub Actions |

## Nguồn

Repo dùng [MIT](LICENSE). Skill lấy từ nguồn khác giữ giấy phép riêng trong thư mục của nó.

| Nguồn | Giấy phép | Skill |
| --- | --- | --- |
| [161seconds/api-contract-guard](https://github.com/161seconds/api-contract-guard), revision-document | MIT | `api-contract-guard`, `migration-safety-review`, `project-kickoff` |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | MIT (phần skill) | `caveman` |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) 5.4.0 | MIT | `ponytail` |
| [mattpocock/skills](https://github.com/mattpocock/skills) | MIT | `handoff` |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | MIT | `tdd-workflow`, `code-review`, `security-review` |
| [obra/superpowers](https://github.com/obra/superpowers) | MIT | `systematic-debugging`, `verification-before-completion` |
| [wshobson/agents](https://github.com/wshobson/agents) | MIT | `dotnet-backend-patterns`, `postgresql-table-design`, `sql-optimization-patterns`, `github-actions-templates`, `openapi-spec-generation` |
| [anthropics/skills](https://github.com/anthropics/skills) | Apache 2.0 | `frontend-design` |
