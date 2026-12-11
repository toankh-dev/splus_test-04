# /workplace/.storage/workspaces/01a2636e-01ee-732b-9543-7dfe071c072a/tmpw8bekpra

設計書(設計IR)から生成されたプロジェクトです。

## セットアップとテスト

```bash
./setup.sh        # 依存関係をインストールしてテストを実行
SETUP_ONLY=1 ./setup.sh   # インストールのみ
```

Windowsでは `./setup.ps1`(インストールのみは `-SetupOnly`)を使います。

## 環境

- 言語: python
- テスト: `pytest`

## 設計との対応

ソースコード中の `design-id: <ID>` というコメントの `<ID>` は、設計IR(`.design/ir/`)の項目のIDです(クラス、メソッド、API、画面など)。対応表は `.design/generation/trace.json` にあります。
