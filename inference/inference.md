체크포인트 다운로드 

```bash
hf download "model name" --local-dir "local directory"
```

Start the GR00T server in the GR00T environment:

```bash
uv run --no-sync python gr00t/eval/run_gr00t_server.py \
  --embodiment-tag NEW_EMBODIMENT \
  --model-path "model directory"
  --device cuda \
  --host 0.0.0.0 \
  --port 5555
```