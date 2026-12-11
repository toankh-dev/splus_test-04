# Support test debugging

固定されたテスト・デバッグ用の一時結果を返す Python モジュールです。

## セットアップ

Python 3 と pip が利用できる環境で、プロジェクトのルートから実行します。

```bash
SETUP_ONLY=1 bash setup.sh
```

通常のセットアップでは依存関係をインストールした後、凍結されたテストを実行します。

```bash
bash setup.sh
```

Windows では `setup.ps1` を使用できます。インストールだけの場合は
`./setup.ps1 -SetupOnly` を指定してください。

## 起動

このプロジェクトには Web サーバーや常駐プロセスはありません。公開されている固定結果関数を読み込み、結果を表示する起動スモークを次のコマンドで実行できます。

```bash
bash start.sh
```

## テスト

```bash
python -m pytest -q
```

## 依存関係

実行時コードは Python 標準ライブラリだけを使用します。そのため `requirements.txt` に外部ランタイム依存はありません。テスト・型チェック用の依存関係は `requirements-dev.txt` にあります。

## 設計との対応

ソースコード中の `design-id: <ID>` コメントは、設計 IR の項目 ID に対応します。
