# /workplace/.storage/workspaces/01a2636e-01ee-732b-9543-7dfe071c072a/tmpw8bekpra

設計書(設計IR)から生成されたプロジェクトです。

## セットアップとテスト

```bash
./setup.sh        # 依存関係をインストールしてテストを実行
SETUP_ONLY=1 ./setup.sh   # インストールのみ
bash start.sh     # 公開モジュールを読み込む起動確認
```

このプロジェクトには外部サービスやHTTPインターフェースはありません。`start.sh` は公開クラスを読み込み、各クラスの固定応答を表示して起動可能性を確認します。ファイルモードは環境によって保持されないため、起動時は必ず `bash start.sh` と実行してください。`./start.sh` の直接実行はサポート対象外です。

Windowsでは `./setup.ps1`(インストールのみは `-SetupOnly`)を使います。

## 環境

- 言語: python
- テスト: `pytest`

## 設計との対応

ソースコード中の `design-id: <ID>` というコメントの `<ID>` は、設計IR(`.design/ir/`)の項目のIDです(クラス、メソッド、API、画面など)。対応表は `.design/generation/trace.json` にあります。

## 未実装項目 (Not implemented)

以下の設計IDは生成時の単位としてソースに残っていますが、未実装の処理ではありません。設計で具体的な処理が未定義だったため、現時点では固定応答として実装しています。

- **CLS-001 / CLS-001.MTH-01:** `TempModule.run()` は `temp for testing` を返します。
- **CLS-002 / CLS-002.MTH-01:** `TempModule2.run()` は `temp for debugging` を返します。
- **CLS-003 / CLS-003.MTH-01:** `TempModule3.run()` は `temp for mock test` を返します。

## 未解決の設計仮定

- **ASM-001 (高):** `run()` の戻り値型だけが設計され、操作、文字列の内容、エラー、または副作用が定義されていません。現実装では、各クラスのdocstringおよび固定文字列を契約として扱います。`TempModule` は `temp for testing`、`TempModule2` は `temp for debugging`、`TempModule3` は `temp for mock test` を返し、副作用や想定エラーはありません。将来の設計更新でこの契約を明示的に確定してください。
