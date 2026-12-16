name: VPN Config Collector

on:
  schedule:
    - cron: '0 */2 * * *'
  workflow_dispatch:

permissions:
  contents: write

# aynı anda iki çalışma birbirinin push'unu bozmasın
concurrency:
  group: vpn-collect
  cancel-in-progress: false

jobs:
  collect:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Python kur
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Kutuphane kur
        run: pip install requests

      - name: Calistir
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: python collect_configs.py

      - name: Temizle
        run: python temizle.py configs*.txt

      - name: Kaydet
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git add -f configs*.txt
          git diff --staged --quiet || git commit -m "Guncellendi - $(date)"
          git push
