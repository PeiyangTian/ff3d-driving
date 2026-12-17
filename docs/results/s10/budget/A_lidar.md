# LiDAR-in-mask coverage and localization

Fixed oracle identities, all GT denominators; LiDAR rule/head tier LiDAR, native UniDepth inference tier LiDAR-free.

| class | range | method | N GT | N lifted | R@2 [95%] |
|---|---|---|---|---|---|
| car | 0-10 | lidar rule | 160 | 160 | 100.0 [100.0, 100.0]% |
| car | 0-10 | lidar head | 160 | 160 | 100.0 [100.0, 100.0]% |
| car | 0-10 | unidepth head | 160 | 160 | 100.0 [100.0, 100.0]% |
| car | 10-20 | lidar rule | 1129 | 1105 | 92.2 [88.9, 95.5]% |
| car | 10-20 | lidar head | 1129 | 1105 | 92.6 [89.5, 95.6]% |
| car | 10-20 | unidepth head | 1129 | 1129 | 92.6 [88.7, 96.2]% |
| car | 20-30 | lidar rule | 1487 | 1459 | 78.4 [74.7, 82.0]% |
| car | 20-30 | lidar head | 1487 | 1459 | 79.9 [76.8, 83.0]% |
| car | 20-30 | unidepth head | 1487 | 1487 | 82.2 [78.3, 86.3]% |
| car | 30-40 | lidar rule | 1592 | 1388 | 54.3 [50.5, 58.0]% |
| car | 30-40 | lidar head | 1592 | 1388 | 59.0 [55.6, 62.4]% |
| car | 30-40 | unidepth head | 1592 | 1592 | 69.8 [65.8, 73.5]% |
| car | 40-inf | lidar rule | 1399 | 1023 | 45.2 [41.5, 49.0]% |
| car | 40-inf | lidar head | 1399 | 1023 | 47.5 [43.9, 51.0]% |
| car | 40-inf | unidepth head | 1399 | 1399 | 60.4 [57.1, 63.4]% |
| pedestrian | 0-10 | lidar rule | 113 | 113 | 99.1 [96.6, 100.0]% |
| pedestrian | 0-10 | lidar head | 113 | 113 | 99.1 [96.6, 100.0]% |
| pedestrian | 0-10 | unidepth head | 113 | 113 | 100.0 [100.0, 100.0]% |
| pedestrian | 10-20 | lidar rule | 504 | 497 | 92.1 [89.1, 94.5]% |
| pedestrian | 10-20 | lidar head | 504 | 497 | 91.5 [88.4, 94.4]% |
| pedestrian | 10-20 | unidepth head | 504 | 504 | 92.1 [88.7, 94.8]% |
| pedestrian | 20-30 | lidar rule | 731 | 685 | 82.8 [79.3, 85.9]% |
| pedestrian | 20-30 | lidar head | 731 | 685 | 83.2 [79.4, 86.5]% |
| pedestrian | 20-30 | unidepth head | 731 | 731 | 74.6 [70.9, 78.5]% |
| pedestrian | 30-40 | lidar rule | 795 | 661 | 67.3 [61.4, 72.4]% |
| pedestrian | 30-40 | lidar head | 795 | 661 | 68.2 [62.3, 73.7]% |
| pedestrian | 30-40 | unidepth head | 795 | 795 | 60.4 [56.2, 65.0]% |
| pedestrian | 40-inf | lidar rule | 0 | 0 | -- |
| pedestrian | 40-inf | lidar head | 0 | 0 | -- |
| pedestrian | 40-inf | unidepth head | 0 | 0 | -- |
