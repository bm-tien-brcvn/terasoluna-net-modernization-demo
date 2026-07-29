# CLAUDE.md - BSW TERASOLUNA.NET Replacement Demo V02

## 1. Mission

このリポジトリは、F-GDC/商品中計向けTERASOLUNA.NETリプレイスのデモ開発用です。
目的は、TERASOLUNA.NET + .NET Framework + VB.NET資産を、.NET 10 LTS / ASP.NET Core / C# / SQL Server / EF Core＋Dapperへ段階的にモダナイズする考え方を、小さな疑似デモで説明できるようにすることです。

## 2. Fixed Context

- Target system: F-GDC/商品中計
- TERASOLUNA.NET利用: 確定前提
- Current language: VB.NET
- Current DB: SQL Server 2019
- Current report: ExcelCreator 2016
- Current integration: HULFT-HUB / HULFT8
- Current auth: Form認証
- Target runtime: .NET 10 LTS
- Target stack: ASP.NET Core / C# / EF Core + Dapper / Serilog / FluentValidation / xUnit
- Legacy .NET Demo is pseudo-source and is not required to compile unless explicitly approved.
- This demo is not real F-GDC specification reproduction.

## 3. Repository Structure

```text
legacy-net-demo/
  疑似Legacy .NET資産。VB.NET、TERASOLUNA.NET風依存、Form認証、ExcelCreator風帳票、HULFT風連携。
  原則として実行・コンパイル必須ではない。

modernized-net10-demo/
  .NET 10 LTS / ASP.NET Core / C# のModernized Demo。
  主な実行対象。

migration-and-comparison/
  現行資産マッピング、SQL資産整理、帳票比較、HULFT比較、現新比較、リスク一覧。

docs/
  Phase 0、設計、標準、Spec Pack、デモ資料。
```

## 4. Core Rule

Always start with a plan.
Do not edit files or run commands until the human approves the plan.
OpenAI review results do not approve changes; the human decides acceptance and promotion to Approved.

## 5. Security Rule

Never read, create, or include real customer data, real connection strings, secrets, certificates, HULFT real management information, real report data, license keys, or production credentials.

Before calling any external API for review, sanitize and confirm the review input.

## 6. Single Source of Truth

For each ticket, the single source of truth is:

```text
docs/changes/<TICKET_ID>/spec-pack.md
```

If a requirement is not in the Spec Pack, do not implement it without recording it in `open-issues.md`.

## 7. SDD Workflow

For every task:

1. Read CLAUDE.md and relevant docs
2. Read the Spec Pack
3. Produce a plan
4. Wait for human approval
5. Execute small changes
6. Run applicable tests
7. Produce self-review
8. Run OpenAI independent review when required
9. Let the human decide acceptance
10. Record evidence
