# README.md

## プロジェクトの内容

シンプルなブロック崩しゲーム

## 方針

- Pythonのモダンな最新ライブラリを使って、シンプルなゲームアプリのサンプルを示す。
- Webアプリ、SPA、WPA


## 技術スタック

- python
- reflex
- uv
- git
- pytest
- ruff
- mypy

## アプリケーションの起動

Reflex開発サーバーを起動するには、プロジェクトのルートディレクトリで以下のコマンドを実行してください。

1.  必要な依存関係をインストールします（まだ行っていない場合）。
    ```bash
    uv sync
    ```
2.  Reflexアプリケーションを実行します。
    ```bash
    uv run reflex run --env prod
    ```
    サーバーが起動すると、`http://localhost:3000/`でアプリケーションにアクセスできるようになります。
