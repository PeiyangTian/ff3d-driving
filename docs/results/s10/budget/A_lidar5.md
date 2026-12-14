# Paired restriction to at least five full-mask LiDAR returns

Restriction uses LiDAR for diagnosis only. Points counted in the entire mask, not its eroded core. Paired 1,000 val-scene draws.

| class | method | N restricted GT | R@2 [95%] | minus UniDepth points [95%] |
|---|---|---|---|---|
| car | lidar rule | 4538 | 76.3 [73.3, 79.2]% | -3.570 [-6.138, -0.865] |
| car | lidar head | 4538 | 78.2 [75.5, 80.7]% | -1.653 [-3.985, +0.579] |
| car | unidepth head | 4538 | 79.8 [77.2, 82.5]% | +0.000 [+0.000, +0.000] |
| pedestrian | lidar rule | 1461 | 86.6 [84.0, 88.8]% | +5.133 [+2.764, +7.461] |
| pedestrian | lidar head | 1461 | 87.3 [84.8, 89.4]% | +5.818 [+3.303, +8.278] |
| pedestrian | unidepth head | 1461 | 81.5 [77.9, 84.7]% | +0.000 [+0.000, +0.000] |
