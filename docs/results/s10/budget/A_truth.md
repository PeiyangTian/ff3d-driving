# Range and bearing truth controls

Diagnostic fixed oracle annotation identities, ego BEV about the calibrated camera origin; distinct from detection reassignment above. Missing predictions stay misses. No inference claim for truth controls.

| head | class | control | N GT | misses | R@2 [95%] |
|---|---|---|---|---|---|
| primary | car | predicted | 5767 | 1383 | 76.0 [73.8, 78.2]% |
| primary | car | true range / predicted bearing | 5767 | 1 | 100.0 [99.9, 100.0]% |
| primary | car | predicted range / true bearing | 5767 | 1372 | 76.2 [73.9, 78.4]% |
| primary | pedestrian | predicted | 2143 | 541 | 74.8 [71.0, 78.3]% |
| primary | pedestrian | true range / predicted bearing | 2143 | 2 | 99.9 [99.8, 100.0]% |
| primary | pedestrian | predicted range / true bearing | 2143 | 539 | 74.8 [71.1, 78.5]% |
| 700 | car | predicted | 5767 | 1248 | 78.4 [76.3, 80.5]% |
| 700 | car | true range / predicted bearing | 5767 | 1 | 100.0 [99.9, 100.0]% |
| 700 | car | predicted range / true bearing | 5767 | 1237 | 78.6 [76.5, 80.6]% |
| 700 | pedestrian | predicted | 2143 | 519 | 75.8 [71.7, 79.4]% |
| 700 | pedestrian | true range / predicted bearing | 2143 | 2 | 99.9 [99.8, 100.0]% |
| 700 | pedestrian | predicted range / true bearing | 2143 | 517 | 75.9 [71.7, 79.5]% |
