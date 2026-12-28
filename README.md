# sample-clock

Audit sensor timestamps for dropped samples and clock jitter.

Timestamps are in seconds. Each positive interval is rounded to the nearest nominal period count. Gaps are estimates and cannot distinguish packet loss from a paused device.

## Try the example

Run with Python 3.10+ from this directory. Only the standard library is required.

```sh
python main.py
python test.py
```

Copy [example.json](example.json) to `input.json`, edit the values and run `python main.py input.json`. The command prints JSON to standard output. To use it in another script, import `run` from `main` and pass the input fields as keyword arguments.

## Example output

```json
{
  "gaps": [
    {
      "index": 3,
      "missing": 2
    }
  ],
  "non_monotone": [
    5
  ],
  "rms_jitter_ms": 0.7071067811865464
}
```
