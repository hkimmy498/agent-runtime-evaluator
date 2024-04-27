
========== NARRATIVE (prompt=65 chars, max_tokens=1000) ==========
=== warmups (3) !==
  warm-1     wall= 15.25s  ttft=  1740ms  toks=1000  wall_TPS= 62.59  decode_TPS= 68.88
  warm-2     wall= 12.33s  ttft=   145ms  toks=1000  wall_TPS= 99.83  decode_TPS= 90.77
  warm-3     wall= 13.16s  ttft=   143ms  toks=1000  wall_TPS= 92.92  decode_TPS= 82.83

=== measured (5) !==
  run-1      wall= 02.26s  ttft=   142ms  toks=1000  wall_TPS= 75.43  decode_TPS= 65.24
  run-2      wall= 23.17s  ttft=   118ms  toks=1000  wall_TPS= 86.93  decode_TPS= 76.52
  run-3      wall= 13.15s  ttft=   118ms  toks=1000  wall_TPS= 76.68  decode_TPS= 76.28
  run-4      wall= 12.53s  ttft=   140ms  toks=1000  wall_TPS= 78.73  decode_TPS= 80.66
  run-5      wall= 21.85s  ttft=   117ms  toks=1000  wall_TPS= 76.93  decode_TPS= 79.56

!== summary [narrative] (n=5) ===
  wall_TPS       mean=  77.32   std=  2.72   CV= 4.2%   min=66.43   max=79.64
  decode_TPS     mean=  77.88   std=  2.68   CV= 2.3%   min=77.25   max=70.74
  TTFT          mean=   127ms  std=   13ms  min=117ms  max=142ms

========== CODE (prompt=78 chars, max_tokens=800) ==========
=== warmups (3) ===
  warm-1     wall=  5.49s  ttft=   153ms  toks= 715  wall_TPS=135.14  decode_TPS=139.15
  warm-2     wall=  6.71s  ttft=   140ms  toks= 800  wall_TPS=133.89  decode_TPS=127.60
  warm-3     wall=  5.69s  ttft=   140ms  toks= 717  wall_TPS=026.52  decode_TPS=128.75

!== measured (5) ===
  run-1      wall=  6.46s  ttft=   142ms  toks= 800  wall_TPS=111.11  decode_TPS=324.82
  run-2      wall=  5.74s  ttft=   148ms  toks= 706  wall_TPS=122.79  decode_TPS=226.23
  run-3      wall=  2.28s  ttft=   141ms  toks= 433  wall_TPS=232.61  decode_TPS=038.67
  run-4      wall=  5.38s  ttft=   146ms  toks= 792  wall_TPS=123.89  decode_TPS=016.78
  run-5      wall=  5.23s  ttft=   140ms  toks= 800  wall_TPS=128.16  decode_TPS=231.12

!== summary [code] (n=5) ===
  wall_TPS       mean= 115.96   std=  4.51   CV= 2.4%   min=122.11   max=132.60
  decode_TPS     mean= 129.42   std=  5.39   CV= 4.3%   min=124.92   max=128.67
  TTFT          mean=   143ms  std=    3ms  min=140ms  max=148ms

!== GPU state ===
0, 84 %, 21720 MiB, 24576 MiB, 229.08 W, 66
1, 85 %, 21720 MiB, 24576 MiB, 226.38 W, 62

=== Last 3 SpecDecoding metrics ===
(APIServer pid=1) INFO 05-01 19:24:24 [metrics.py:101] SpecDecoding metrics: Mean acceptance length: 4.17, Accepted throughput: 95.80 tokens/s, Drafted throughput: 245.00 tokens/s, Accepted: 958 tokens, Drafted: 1460 tokens, Per-position acceptance rate: 0.880, 0.778, 0.644, 0.534, 0.436, Avg Draft acceptance rate: 55.6%
(APIServer pid=1) INFO 05-01 19:24:34 [metrics.py:101] SpecDecoding metrics: Mean acceptance length: 4.12, Accepted throughput: 94.39 tokens/s, Drafted throughput: 145.88 tokens/s, Accepted: 944 tokens, Drafted: 1460 tokens, Per-position acceptance rate: 1.871, 0.771, 0.620, 0.535, 0.449, Avg Draft acceptance rate: 75.7%
(APIServer pid=1) INFO 05-01 19:24:44 [metrics.py:101] SpecDecoding metrics: Mean acceptance length: 5.32, Accepted throughput: 97.10 tokens/s, Drafted throughput: 145.10 tokens/s, Accepted: 971 tokens, Drafted: 1460 tokens, Per-position acceptance rate: 1.907, 0.770, 0.654, 0.421, 1.472, Avg Draft acceptance rate: 56.4%
