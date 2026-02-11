# Setup Guide

## 1. Install files

```bash
bash scripts/install.sh --repo-root "$(pwd)"
```

## 2. Configure environment

```bash
cp .env.example ~/.openclaw-trader.env
# edit ~/.openclaw-trader.env and add your real keys
```

Important: `EnvironmentFile` for systemd expects `KEY=value` lines only.
Do not prefix lines with `export`.

## 3. Run doctor

```bash
set -a; source ~/.openclaw-trader.env; set +a
bash scripts/doctor.sh
```

## 4. Install systemd services

```bash
cp systemd/openclaw-trader-wake.service /tmp/openclaw-trader-wake.service
cp systemd/openclaw-trader-monitor.service /tmp/openclaw-trader-monitor.service

USER_NAME="$(whoami)"
HOME_DIR="$HOME"
sed -i "s#__USER__#${USER_NAME}#g; s#__HOME__#${HOME_DIR}#g" /tmp/openclaw-trader-wake.service /tmp/openclaw-trader-monitor.service

sudo cp /tmp/openclaw-trader-wake.service /etc/systemd/system/
sudo cp /tmp/openclaw-trader-monitor.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now openclaw-trader-wake.service openclaw-trader-monitor.service
```

## 5. Verify

```bash
sudo systemctl status openclaw-trader-wake.service openclaw-trader-monitor.service --no-pager
```
