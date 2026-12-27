# Exact summary-cell changes

Captured from the actual page updateSummary output in the Node DOM harness; no browser layout claim. Each row records only changed cells. The JSON captures alongside this file include full-precision statistics and unchanged cells. Starting defaults and explicit log-linear are tested for every existing input. No new research data were created.

## Combined final changes

| Example / model / treatment | Exact displayed changes |
|---|---|
| sample / auto / Placebo | AIC: `-42.56` → `-9.963`; AICc: `-40.56` → `-7.963`; BIC: `-43.17` → `-10.58`; Q: `0.000` → `0.201`; Dispersion: `0.000` → `0.067`; Prediction interval: `-0.009 to 0.009` → `-`; RMSE: `0.004` → `0.224`; AUC: `-0.000` → `-0.011`; Averaged AUC: `0.003` → `-0.005`; Averaged target: `0.000` → `-0.000` |
| sample / auto / DrugA | Model detail: `FP(-1,0)` → `FP(1)`; AIC: `-48.11` → `-8.517`; AICc: `-48.11` → `-4.517`; BIC: `-49.91` → `-9.419`; Q: `0.000` → `0.090`; df: `1.000` → `2.000`; Dispersion: `0.000` → `0.045`; Prediction interval: `0.560 to 0.561` → `-`; RMSE: `0.000` → `0.173`; R2: `1.000` → `0.987`; AUC: `22.87` → `27.09`; Averaged AUC: `22.87` → `27.04`; Target: `0.560` → `0.484`; Averaged target: `0.560` → `0.484` |
| sample / auto / DrugB | Model detail: `FP(-1,0.5)` → `FP(1)`; AIC: `-33.40` → `-12.17`; AICc: `-33.40` → `-8.174`; BIC: `-35.20` → `-13.08`; Q: `0.000` → `0.027`; df: `1.000` → `2.000`; Dispersion: `0.000` → `0.013`; Prediction interval: `0.414 to 0.427` → `-`; RMSE: `0.002` → `0.094`; R2: `1.000` → `0.996`; AUC: `20.15` → `21.70`; Averaged AUC: `20.15` → `21.70`; Target: `0.420` → `0.413`; Averaged target: `0.420` → `0.413` |
| sample / auto / DrugC | Model detail: `FP(0.5,2)` → `FP(1)`; AIC: `-28.53` → `-9.817`; AICc: `-28.53` → `-5.817`; BIC: `-30.33` → `-10.72`; Q: `0.000` → `0.058`; df: `1.000` → `2.000`; Dispersion: `0.000` → `0.029`; Prediction interval: `0.533 to 0.563` → `-`; RMSE: `0.004` → `0.140`; R2: `1.000` → `0.986`; AUC: `24.04` → `21.94`; Averaged AUC: `24.04` → `21.97`; Target: `0.548` → `0.439`; Averaged target: `0.548` → `0.440` |
| sample / log_linear / Placebo | AIC: `-` → `-2.617`; AICc: `-` → `-0.617`; BIC: `-` → `-3.231`; Q: `0.377` → `1.261`; df: `-` → `3.000`; Dispersion: `-` → `0.420`; Prediction interval: `-0.602 to 0.602` → `-`; RMSE: `0.307` → `0.561` |
| sample / log_linear / DrugA | Emax: `0.222` → `0.225`; AIC: `-` → `-4.942`; AICc: `-` → `-0.942`; BIC: `-` → `-5.844`; Q: `0.095` → `0.297`; df: `-` → `2.000`; Dispersion: `-` → `0.148`; Prediction interval: `0.210 to 0.909` → `-`; RMSE: `0.178` → `0.314`; R2: `0.877` → `0.888`; AUC: `21.85` → `22.18`; Averaged AUC: `21.90` → `22.18`; Target: `0.560` → `0.568`; Averaged target: `0.561` → `0.568` |
| sample / log_linear / DrugB | Emax: `0.216` → `0.219`; AIC: `-` → `-3.958`; AICc: `-` → `0.042`; BIC: `-` → `-4.859`; Q: `0.123` → `0.412`; df: `-` → `2.000`; Dispersion: `-` → `0.206`; Prediction interval: `0.187 to 0.981` → `-`; RMSE: `0.203` → `0.370`; R2: `0.825` → `0.830`; AUC: `22.55` → `22.90`; Averaged AUC: `22.60` → `22.90`; Target: `0.584` → `0.594`; Averaged target: `0.586` → `0.594` |
| sample / log_linear / DrugC | Emax: `0.231` → `0.235`; AIC: `-` → `-4.765`; AICc: `-` → `-0.765`; BIC: `-` → `-5.666`; Q: `0.093` → `0.315`; df: `-` → `2.000`; Dispersion: `-` → `0.157`; Prediction interval: `0.318 to 1.007` → `-`; RMSE: `0.176` → `0.324`; R2: `0.794` → `0.797`; AUC: `25.28` → `25.62`; Averaged AUC: `25.34` → `25.62`; Target: `0.662` → `0.671`; Averaged target: `0.664` → `0.671` |
| antidepressants / auto / Fluoxetine | Summary row removed (no eligible fitted model) |
| antidepressants / auto / Placebo | Summary row removed (no eligible fitted model) |
| antidepressants / auto / Sertraline | Summary row removed (no eligible fitted model) |
| antidepressants / auto / Paroxetine | Summary row removed (no eligible fitted model) |
| antidepressants / log_linear / Fluoxetine | AIC: `-` → `-4.322`; BIC: `-` → `-5.629`; Q: `0.042` → `0.085`; df: `-` → `1.000`; Dispersion: `-` → `0.085`; Prediction interval: `0.008 to 0.579` → `-`; RMSE: `0.146` → `0.206` |
| antidepressants / log_linear / Placebo | AIC: `-` → `-21.82`; AICc: `-` → `-20.82`; BIC: `-` → `-22.03`; Q: `0.057` → `0.113`; df: `-` → `5.000`; Dispersion: `-` → `0.023`; Prediction interval: `-0.190 to 0.190` → `-`; RMSE: `0.097` → `0.137` |
| antidepressants / log_linear / Sertraline | AIC: `-` → `-6.601`; BIC: `-` → `-7.907`; Q: `0.014` → `0.027`; df: `-` → `1.000`; Dispersion: `-` → `0.027`; Prediction interval: `0.082 to 0.405` → `-`; RMSE: `0.082` → `0.116` |
| antidepressants / log_linear / Paroxetine | AIC: `-` → `-12.52`; BIC: `-` → `-13.83`; df: `-` → `1.000`; Dispersion: `-` → `0.001`; Prediction interval: `0.250 to 0.323` → `-`; RMSE: `0.019` → `0.027` |
| diabetes / auto / Metformin | Model detail: `FP(-1)` → `FP(-0.5)`; AIC: `-10.36` → `-263.38`; AICc: `-8.358` → `-261.38`; BIC: `-10.97` → `-263.99`; Q: `0.182` → `0.000`; Dispersion: `0.061` → `0.000`; Prediction interval: `-2.865 to -1.899` → `-`; RMSE: `0.213` → `0.000`; R2: `0.689` → `1.000`; AUC: `-2682.7` → `-2226.7`; Averaged AUC: `-2589.5` → `-2226.7`; Target: `-2.382` → `-1.343`; Averaged target: `-2.199` → `-1.343` |
| diabetes / auto / Placebo | Summary row removed (no eligible fitted model) |
| diabetes / auto / Rosiglitazone | Summary row removed (no eligible fitted model) |
| diabetes / log_linear / Metformin | AIC: `-` → `-10.31`; AICc: `-` → `-8.312`; BIC: `-` → `-10.93`; Q: `0.081` → `0.184`; df: `-` → `3.000`; Dispersion: `-` → `0.061`; Prediction interval: `-1.001 to -0.443` → `-`; RMSE: `0.142` → `0.215`; R2: `-0.867` → `-0.690`; Averaged AUC: `-1677.3` → `-2092.3`; Averaged target: `-0.579` → `-0.722` |
| diabetes / log_linear / Placebo | AIC: `-` → `-4.170`; BIC: `-` → `-5.476`; Q: `0.046` → `0.091`; df: `-` → `1.000`; Dispersion: `-` → `0.091`; Prediction interval: `-0.296 to 0.296` → `-`; RMSE: `0.151` → `0.214` |
| diabetes / log_linear / Rosiglitazone | Emax: `-0.399` → `-0.403`; AIC: `-` → `-3.948`; BIC: `-` → `-5.254`; Q: `0.039` → `0.102`; df: `-` → `1.000`; Dispersion: `-` → `0.102`; Prediction interval: `-1.329 to -0.778` → `-`; RMSE: `0.140` → `0.226`; AUC: `-6973.1` → `-7037.1`; Averaged AUC: `-5492.1` → `-7037.1`; Target: `-1.054` → `-1.063`; Averaged target: `-0.830` → `-1.063` |
| pubBias / auto / Active | Summary row removed (no eligible fitted model) |
| pubBias / log_linear / Active | AIC: `-` → `-751.30`; AICc: `-` → `-750.80`; BIC: `-` → `-751.00`; df: `-` → `9.000`; Dispersion: `-` → `0.000`; Prediction interval: `-0.000 to 0.000` → `-` |
| vaccine / auto / Placebo | Summary row removed (no eligible fitted model) |
| vaccine / log_linear / Placebo | df: `-` → `3.000`; Dispersion: `-` → `0.000`; Prediction interval: `0.000 to 0.000` → `-` |
| diagnostic / auto / RapidAg | AIC: `-200.77` → `-1.951`; AICc: `-196.77` → `2.049`; BIC: `-201.67` → `-2.853`; Q: `0.000` → `0.804`; Dispersion: `0.000` → `0.402`; Prediction interval: `0.821 to 0.821` → `-`; RMSE: `0.000` → `0.518`; Averaged AUC: `1.382` → `0.937` |
| diagnostic / auto / PCR | Summary row removed (no eligible fitted model) |
| diagnostic / log_linear / RapidAg | df: `-` → `2.000`; Dispersion: `-` → `0.000`; Prediction interval: `0.000 to 0.000` → `-` |
| diagnostic / log_linear / PCR | df: `-` → `1.000`; Dispersion: `-` → `0.000`; Prediction interval: `0.000 to 0.000` → `-` |
| survival / auto / Nivolumab | Summary row removed (Oncology Survival fixture excluded) |
| survival / log_linear / Nivolumab | Summary row removed (Oncology Survival fixture excluded) |
| ipd / auto / DrugA | AIC: `-33.30` → `-39.21`; AICc: `-27.30` → `-33.21`; BIC: `-34.08` → `-39.99`; Q: `0.003` → `0.001`; Dispersion: `0.001` → `0.000`; Prediction interval: `-0.004 to 0.118` → `-`; RMSE: `0.024` → `0.013`; R2: `0.999` → `1.000`; AUC: `9.231` → `9.240`; Averaged AUC: `9.231` → `9.240` |
| ipd / auto / Placebo | Summary row removed (no eligible fitted model) |
| ipd / log_linear / DrugA | AIC: `-` → `-1.153`; AICc: `-` → `0.180`; BIC: `-` → `-1.544`; Q: `1.331` → `2.661`; df: `-` → `4.000`; Dispersion: `-` → `0.665`; Prediction interval: `-0.788 to 1.234` → `-`; RMSE: `0.516` → `0.730`; Averaged AUC: `10.63` → `10.74`; Averaged target: `0.220` → `0.223` |
| ipd / log_linear / Placebo | AIC: `-` → `-5.539`; BIC: `-` → `-6.846`; Q: `0.023` → `0.046`; df: `-` → `1.000`; Dispersion: `-` → `0.046`; Prediction interval: `-0.210 to 0.210` → `-`; RMSE: `0.107` → `0.152` |
| component / auto / A+B | Summary row removed (no eligible fitted model) |
| component / auto / Placebo | Summary row removed (no eligible fitted model) |
| component / log_linear / A+B | AIC: `-` → `-8.561`; BIC: `-` → `-9.868`; Q: `0.003` → `0.010`; df: `-` → `1.000`; Dispersion: `-` → `0.010`; Prediction interval: `0.556 to 0.717` → `-`; RMSE: `0.041` → `0.071` |
| component / log_linear / Placebo | AIC: `-` → `-15.06`; AICc: `-` → `-11.06`; BIC: `-` → `-15.96`; Q: `0.003` → `0.010`; df: `-` → `2.000`; Dispersion: `-` → `0.005`; Prediction interval: `-0.066 to 0.066` → `-`; RMSE: `0.034` → `0.058` |

## F08 isolated against starting code

| Example / model / treatment | Exact displayed changes |
|---|---|
| sample / auto / Placebo | AIC: `-42.56` → `-37.90`; AICc: `-40.56` → `-35.90`; BIC: `-43.17` → `-38.51`; Prediction interval: `-0.009 to 0.009` → `-0.015 to 0.015`; RMSE: `0.004` → `0.007`; Averaged AUC: `0.003` → `0.002` |
| sample / auto / DrugA | AIC: `-48.11` → `-41.60`; AICc: `-48.11` → `-41.60`; BIC: `-49.91` → `-43.40`; Prediction interval: `0.560 to 0.561` → `0.559 to 0.562`; RMSE: `0.000` → `0.001` |
| sample / auto / DrugB | AIC: `-33.40` → `-29.72`; AICc: `-33.40` → `-29.72`; BIC: `-35.20` → `-31.52`; Prediction interval: `0.414 to 0.427` → `0.408 to 0.433`; RMSE: `0.002` → `0.004`; AUC: `20.15` → `20.14`; Averaged AUC: `20.15` → `20.14` |
| sample / auto / DrugC | AIC: `-28.53` → `-25.12`; AICc: `-28.53` → `-25.12`; BIC: `-30.33` → `-26.92`; Prediction interval: `0.533 to 0.563` → `0.522 to 0.575`; RMSE: `0.004` → `0.008`; Averaged AUC: `24.04` → `24.03` |
| sample / log_linear / Placebo | Q: `0.377` → `1.261`; Prediction interval: `-0.602 to 0.602` → `-1.101 to 1.101`; RMSE: `0.307` → `0.561` |
| sample / log_linear / DrugA | Emax: `0.222` → `0.225`; Q: `0.095` → `0.297`; Prediction interval: `0.210 to 0.909` → `-0.048 to 1.184`; RMSE: `0.178` → `0.314`; R2: `0.877` → `0.888`; AUC: `21.85` → `22.18`; Averaged AUC: `21.90` → `22.26`; Target: `0.560` → `0.568`; Averaged target: `0.561` → `0.570` |
| sample / log_linear / DrugB | Emax: `0.216` → `0.219`; Q: `0.123` → `0.412`; Prediction interval: `0.187 to 0.981` → `-0.133 to 1.320`; RMSE: `0.203` → `0.370`; R2: `0.825` → `0.830`; AUC: `22.55` → `22.90`; Averaged AUC: `22.60` → `22.97`; Target: `0.584` → `0.594`; Averaged target: `0.586` → `0.595` |
| sample / log_linear / DrugC | Emax: `0.231` → `0.235`; Q: `0.093` → `0.315`; Prediction interval: `0.318 to 1.007` → `0.037 to 1.306`; RMSE: `0.176` → `0.324`; R2: `0.794` → `0.797`; AUC: `25.28` → `25.62`; Averaged AUC: `25.34` → `25.69`; Target: `0.662` → `0.671`; Averaged target: `0.664` → `0.673` |
| antidepressants / auto / Fluoxetine | Model detail: `FP(-2,1)` → `FP(-2,0.5)`; AIC: `-138.86` → `-137.47`; AICc: `-138.86` → `-137.47`; BIC: `-141.47` → `-140.09`; Prediction interval: `0.297 to 0.297` → `0.195 to 0.195`; AUC: `52.78` → `42.89`; Averaged AUC: `52.78` → `42.89`; Target: `0.297` → `0.195`; Averaged target: `0.297` → `0.195` |
| antidepressants / auto / Placebo | AIC: `-433.79` → `-434.85`; AICc: `-432.79` → `-433.85`; BIC: `-434.00` → `-435.06`; R2: `0.000` → `-0.000`; AUC: `-0.000` → `0.000`; Averaged AUC: `-0.000` → `0.000`; Target: `-0.000` → `0.000` |
| antidepressants / auto / Sertraline | Model detail: `FP(-1,0)` → `FP(-1,1)`; AIC: `-138.39` → `-137.00`; AICc: `-138.39` → `-137.00`; BIC: `-141.00` → `-139.62`; Prediction interval: `0.137 to 0.137` → `0.314 to 0.314`; AUC: `25.82` → `30.27`; Averaged AUC: `25.82` → `30.27`; Target: `0.137` → `0.314`; Averaged target: `0.137` → `0.314` |
| antidepressants / auto / Paroxetine | Model detail: `FP(-1,2)` → `FP(-2,2)`; AIC: `-139.66` → `-138.28`; AICc: `-139.66` → `-138.28`; BIC: `-142.28` → `-140.89`; Prediction interval: `0.389 to 0.389` → `0.522 to 0.522`; AUC: `59.35` → `71.22`; Averaged AUC: `59.35` → `71.22`; Target: `0.389` → `0.522`; Averaged target: `0.389` → `0.522` |
| antidepressants / log_linear / Fluoxetine | Q: `0.042` → `0.085`; Prediction interval: `0.008 to 0.579` → `-0.110 to 0.697`; RMSE: `0.146` → `0.206` |
| antidepressants / log_linear / Placebo | Q: `0.057` → `0.113`; Prediction interval: `-0.190 to 0.190` → `-0.269 to 0.269`; RMSE: `0.097` → `0.137` |
| antidepressants / log_linear / Sertraline | Q: `0.014` → `0.027`; Prediction interval: `0.082 to 0.405` → `0.016 to 0.472`; RMSE: `0.082` → `0.116` |
| antidepressants / log_linear / Paroxetine | Prediction interval: `0.250 to 0.323` → `0.235 to 0.339`; RMSE: `0.019` → `0.027` |
| diabetes / auto / Metformin | Model detail: `FP(-1)` → `FP(-0.5)`; AIC: `-10.36` → `-9.202`; AICc: `-8.358` → `-7.202`; BIC: `-10.97` → `-9.815`; Q: `0.182` → `0.243`; Dispersion: `0.061` → `0.081`; Prediction interval: `-2.865 to -1.899` → `-1.888 to -0.772`; RMSE: `0.213` → `0.247`; R2: `0.689` → `0.602`; AUC: `-2682.7` → `-2203.9`; Averaged AUC: `-2589.5` → `-2140.9`; Target: `-2.382` → `-1.330`; Averaged target: `-2.199` → `-1.204` |
| diabetes / auto / Placebo | AIC: `-5.162` → `-9.805`; AICc: `-5.162` → `-9.805`; BIC: `-6.469` → `-11.11`; Q: `0.056` → `0.005`; Dispersion: `0.056` → `0.005`; Prediction interval: `-0.462 to 0.463` → `-0.144 to 0.146`; RMSE: `0.167` → `0.052`; AUC: `1.873` → `1.667`; Averaged AUC: `8.703` → `1.948`; Averaged target: `0.004` → `0.001` |
| diabetes / auto / Rosiglitazone | Emax: `-0.309` → `-0.331`; AIC: `-5.729` → `-3.846`; AICc: `-5.729` → `-3.846`; BIC: `-7.036` → `-5.153`; Q: `0.042` → `0.108`; Dispersion: `0.042` → `0.108`; Prediction interval: `-1.218 to -0.415` → `-1.515 to -0.230`; RMSE: `0.145` → `0.232`; AUC: `-5404.9` → `-5774.1`; Averaged AUC: `-11644.6` → `-2947.0`; Target: `-0.817` → `-0.872`; Averaged target: `-0.821` → `-0.745` |
| diabetes / log_linear / Metformin | Q: `0.081` → `0.184`; Prediction interval: `-1.001 to -0.443` → `-1.143 to -0.302`; RMSE: `0.142` → `0.215`; R2: `-0.867` → `-0.690`; Averaged AUC: `-1677.3` → `-1738.3`; Averaged target: `-0.579` → `-0.600` |
| diabetes / log_linear / Placebo | Q: `0.046` → `0.091`; Prediction interval: `-0.296 to 0.296` → `-0.419 to 0.419`; RMSE: `0.151` → `0.214` |
| diabetes / log_linear / Rosiglitazone | Emax: `-0.399` → `-0.403`; Q: `0.039` → `0.102`; Prediction interval: `-1.329 to -0.778` → `-1.506 to -0.620`; RMSE: `0.140` → `0.226`; AUC: `-6973.1` → `-7037.1`; Averaged AUC: `-5492.1` → `-5804.2`; Target: `-1.054` → `-1.063`; Averaged target: `-0.830` → `-0.877` |
| ipd / auto / DrugA | AIC: `-33.30` → `-29.83`; AICc: `-27.30` → `-23.83`; BIC: `-34.08` → `-30.61`; Q: `0.003` → `0.006`; Dispersion: `0.001` → `0.002`; Prediction interval: `-0.004 to 0.118` → `-0.029 to 0.143`; RMSE: `0.024` → `0.034` |
| ipd / auto / Placebo | AIC: `-11.29` → `-9.901`; AICc: `-11.29` → `-9.901`; BIC: `-12.59` → `-11.21`; Q: `0.003` → `0.005`; Dispersion: `0.003` → `0.005`; Prediction interval: `-0.100 to 0.100` → `-0.141 to 0.142`; RMSE: `0.036` → `0.051` |
| ipd / log_linear / DrugA | Q: `1.331` → `2.661`; Prediction interval: `-0.788 to 1.234` → `-1.207 to 1.653`; RMSE: `0.516` → `0.730` |
| ipd / log_linear / Placebo | Q: `0.023` → `0.046`; Prediction interval: `-0.210 to 0.210` → `-0.298 to 0.298`; RMSE: `0.107` → `0.152` |
| component / auto / A+B | AIC: `-10.76` → `-8.561`; AICc: `-10.76` → `-8.561`; BIC: `-12.06` → `-9.868`; Q: `0.003` → `0.010`; Dispersion: `0.003` → `0.010`; Prediction interval: `0.522 to 0.751` → `0.439 to 0.834`; RMSE: `0.041` → `0.071`; Averaged AUC: `0.892` → `0.895` |
| component / auto / Placebo | AIC: `-16.35` → `-13.06`; AICc: `-16.35` → `-13.06`; BIC: `-18.16` → `-14.86`; Q: `0.003` → `0.010`; Dispersion: `0.003` → `0.010`; Prediction interval: `-0.107 to 0.122` → `-0.190 to 0.205`; RMSE: `0.034` → `0.058` |
| component / log_linear / A+B | Q: `0.003` → `0.010`; Prediction interval: `0.556 to 0.717` → `0.497 to 0.776`; RMSE: `0.041` → `0.071` |
| component / log_linear / Placebo | Q: `0.003` → `0.010`; Prediction interval: `-0.066 to 0.066` → `-0.114 to 0.114`; RMSE: `0.034` → `0.058` |

## F16 isolated against starting code

| Example / model / treatment | Exact displayed changes |
|---|---|
| sample / log_linear / Placebo | AIC: `-` → `-7.444`; AICc: `-` → `-5.444`; BIC: `-` → `-8.058`; df: `-` → `3.000`; Dispersion: `-` → `0.126`; Prediction interval: `-0.602 to 0.602` → `-0.695 to 0.695` |
| sample / log_linear / DrugA | AIC: `-` → `-8.349`; AICc: `-` → `-4.349`; BIC: `-` → `-9.251`; df: `-` → `2.000`; Dispersion: `-` → `0.048`; Prediction interval: `0.210 to 0.909` → `0.132 to 0.987` |
| sample / log_linear / DrugB | AIC: `-` → `-7.578`; AICc: `-` → `-3.578`; BIC: `-` → `-8.479`; df: `-` → `2.000`; Dispersion: `-` → `0.062`; Prediction interval: `0.187 to 0.981` → `0.098 to 1.071` |
| sample / log_linear / DrugC | AIC: `-` → `-8.434`; AICc: `-` → `-4.434`; BIC: `-` → `-9.336`; df: `-` → `2.000`; Dispersion: `-` → `0.046`; Prediction interval: `0.318 to 1.007` → `0.241 to 1.084` |
| antidepressants / log_linear / Fluoxetine | AIC: `-` → `-5.709`; AICc: `-` → `-5.709`; BIC: `-` → `-7.015`; df: `-` → `1.000`; Dispersion: `-` → `0.042`; Prediction interval: `0.008 to 0.579` → `-0.110 to 0.697` |
| antidepressants / log_linear / Placebo | AIC: `-` → `-25.98`; AICc: `-` → `-24.98`; BIC: `-` → `-26.18`; df: `-` → `5.000`; Dispersion: `-` → `0.011`; Prediction interval: `-0.190 to 0.190` → `-0.209 to 0.209` |
| antidepressants / log_linear / Sertraline | AIC: `-` → `-7.987`; AICc: `-` → `-7.987`; BIC: `-` → `-9.294`; df: `-` → `1.000`; Dispersion: `-` → `0.014`; Prediction interval: `0.082 to 0.405` → `0.016 to 0.472` |
| antidepressants / log_linear / Paroxetine | AIC: `-` → `-13.91`; AICc: `-` → `-13.91`; BIC: `-` → `-15.21`; df: `-` → `1.000`; Dispersion: `-` → `0.001`; Prediction interval: `0.250 to 0.323` → `0.235 to 0.339` |
| diabetes / log_linear / Metformin | AIC: `-` → `-13.60`; AICc: `-` → `-11.60`; BIC: `-` → `-14.21`; df: `-` → `3.000`; Dispersion: `-` → `0.027`; Prediction interval: `-1.001 to -0.443` → `-1.044 to -0.400` |
| diabetes / log_linear / Placebo | AIC: `-` → `-5.556`; AICc: `-` → `-5.556`; BIC: `-` → `-6.863`; df: `-` → `1.000`; Dispersion: `-` → `0.046`; Prediction interval: `-0.296 to 0.296` → `-0.419 to 0.419` |
| diabetes / log_linear / Rosiglitazone | AIC: `-` → `-5.853`; AICc: `-` → `-5.853`; BIC: `-` → `-7.159`; df: `-` → `1.000`; Dispersion: `-` → `0.039`; Prediction interval: `-1.329 to -0.778` → `-1.443 to -0.664` |
| pubBias / log_linear / Active | AIC: `-` → `-751.30`; AICc: `-` → `-750.80`; BIC: `-` → `-751.00`; df: `-` → `9.000`; Dispersion: `-` → `0.000` |
| vaccine / log_linear / Placebo | df: `-` → `3.000`; Dispersion: `-` → `0.000` |
| diagnostic / log_linear / RapidAg | df: `-` → `2.000`; Dispersion: `-` → `0.000` |
| diagnostic / log_linear / PCR | df: `-` → `1.000`; Dispersion: `-` → `0.000` |
| survival / log_linear / Nivolumab | df: `-` → `1.000`; Dispersion: `-` → `0.000` |
| ipd / log_linear / DrugA | AIC: `-` → `-4.619`; AICc: `-` → `-3.286`; BIC: `-` → `-5.010`; df: `-` → `4.000`; Dispersion: `-` → `0.333`; Prediction interval: `-0.788 to 1.234` → `-0.908 to 1.353` |
| ipd / log_linear / Placebo | AIC: `-` → `-6.926`; AICc: `-` → `-6.926`; BIC: `-` → `-8.233`; df: `-` → `1.000`; Dispersion: `-` → `0.023`; Prediction interval: `-0.210 to 0.210` → `-0.298 to 0.298` |
| component / log_linear / A+B | AIC: `-` → `-10.76`; AICc: `-` → `-10.76`; BIC: `-` → `-12.06`; df: `-` → `1.000`; Dispersion: `-` → `0.003`; Prediction interval: `0.556 to 0.717` → `0.522 to 0.751` |
| component / log_linear / Placebo | AIC: `-` → `-18.35`; AICc: `-` → `-14.35`; BIC: `-` → `-19.25`; df: `-` → `2.000`; Dispersion: `-` → `0.002`; Prediction interval: `-0.066 to 0.066` → `-0.081 to 0.081` |

## F17 isolated against starting code

| Example / model / treatment | Exact displayed changes |
|---|---|
| sample / log_linear / DrugA | Averaged AUC: `21.90` → `21.85`; Averaged target: `0.561` → `0.560` |
| sample / log_linear / DrugB | Averaged AUC: `22.60` → `22.55`; Averaged target: `0.586` → `0.584` |
| sample / log_linear / DrugC | Averaged AUC: `25.34` → `25.28`; Averaged target: `0.664` → `0.662` |
| diabetes / log_linear / Metformin | Averaged AUC: `-1677.3` → `-2092.3`; Averaged target: `-0.579` → `-0.722` |
| diabetes / log_linear / Rosiglitazone | Averaged AUC: `-5492.1` → `-6973.1`; Averaged target: `-0.830` → `-1.054` |
| ipd / log_linear / DrugA | Averaged AUC: `10.63` → `10.74`; Averaged target: `0.220` → `0.223` |

## F18 isolated against starting code

| Example / model / treatment | Exact displayed changes |
|---|---|
| sample / auto / Placebo | AIC: `-42.56` → `-14.75`; AICc: `-40.56` → `-12.75`; BIC: `-43.17` → `-15.36`; Q: `0.000` → `0.061`; Dispersion: `0.000` → `0.020`; Prediction interval: `-0.009 to 0.009` → `-0.279 to 0.279`; RMSE: `0.004` → `0.123`; AUC: `-0.000` → `-0.010`; Averaged AUC: `0.003` → `-0.004`; Averaged target: `0.000` → `-0.000` |
| sample / auto / DrugA | Model detail: `FP(-1,0)` → `FP(1)`; AIC: `-48.11` → `-12.01`; AICc: `-48.11` → `-8.014`; BIC: `-49.91` → `-12.92`; Q: `0.000` → `0.028`; df: `1.000` → `2.000`; Dispersion: `0.000` → `0.014`; Prediction interval: `0.560 to 0.561` → `0.257 to 0.721`; RMSE: `0.000` → `0.097`; R2: `1.000` → `0.985`; AUC: `22.87` → `27.39`; Averaged AUC: `22.87` → `27.34`; Target: `0.560` → `0.489`; Averaged target: `0.560` → `0.489` |
| sample / auto / DrugB | Model detail: `FP(-1,0.5)` → `FP(1)`; AIC: `-33.40` → `-16.14`; AICc: `-33.40` → `-12.14`; BIC: `-35.20` → `-17.04`; Q: `0.000` → `0.007`; df: `1.000` → `2.000`; Dispersion: `0.000` → `0.004`; Prediction interval: `0.414 to 0.427` → `0.299 to 0.533`; RMSE: `0.002` → `0.049`; R2: `1.000` → `0.996`; AUC: `20.15` → `21.86`; Averaged AUC: `20.15` → `21.86`; Target: `0.420` → `0.416`; Averaged target: `0.420` → `0.416` |
| sample / auto / DrugC | Model detail: `FP(0.5,2)` → `FP(1)`; AIC: `-28.53` → `-13.23`; AICc: `-28.53` → `-9.234`; BIC: `-30.33` → `-14.13`; Q: `0.000` → `0.019`; df: `1.000` → `2.000`; Dispersion: `0.000` → `0.009`; Prediction interval: `0.533 to 0.563` → `0.252 to 0.631`; RMSE: `0.004` → `0.079`; R2: `1.000` → `0.985`; AUC: `24.04` → `22.09`; Averaged AUC: `24.04` → `22.11`; Target: `0.548` → `0.442`; Averaged target: `0.548` → `0.443` |
| antidepressants / auto / Fluoxetine | Summary row removed (no eligible fitted model) |
| antidepressants / auto / Placebo | Summary row removed (no eligible fitted model) |
| antidepressants / auto / Sertraline | Summary row removed (no eligible fitted model) |
| antidepressants / auto / Paroxetine | Summary row removed (no eligible fitted model) |
| diabetes / auto / Metformin | AIC: `-10.36` → `-279.21`; AICc: `-8.358` → `-277.21`; BIC: `-10.97` → `-279.82`; Q: `0.182` → `0.000`; Dispersion: `0.061` → `0.000`; Prediction interval: `-2.865 to -1.899` → `-2.407 to -2.407`; RMSE: `0.213` → `0.000`; R2: `0.689` → `1.000`; AUC: `-2682.7` → `-2711.0`; Averaged AUC: `-2589.5` → `-2711.0`; Target: `-2.382` → `-2.407`; Averaged target: `-2.199` → `-2.407` |
| diabetes / auto / Placebo | Summary row removed (no eligible fitted model) |
| diabetes / auto / Rosiglitazone | Summary row removed (no eligible fitted model) |
| diabetes / log_linear / Rosiglitazone | Averaged AUC: `-5492.1` → `-6973.1`; Averaged target: `-0.830` → `-1.054` |
| pubBias / auto / Active | Summary row removed (no eligible fitted model) |
| vaccine / auto / Placebo | Summary row removed (no eligible fitted model) |
| diagnostic / auto / RapidAg | AIC: `-200.77` → `-1.951`; AICc: `-196.77` → `2.049`; BIC: `-201.67` → `-2.853`; Q: `0.000` → `0.804`; Dispersion: `0.000` → `0.402`; Prediction interval: `0.821 to 0.821` → `-0.422 to 2.063`; RMSE: `0.000` → `0.518`; Averaged AUC: `1.382` → `0.937` |
| diagnostic / auto / PCR | Summary row removed (no eligible fitted model) |
| survival / auto / Nivolumab | Summary row removed (Oncology Survival fixture excluded) |
| ipd / auto / DrugA | AIC: `-33.30` → `-42.67`; AICc: `-27.30` → `-36.67`; BIC: `-34.08` → `-43.45`; Q: `0.003` → `0.000`; Dispersion: `0.001` → `0.000`; Prediction interval: `-0.004 to 0.118` → `0.033 to 0.081`; RMSE: `0.024` → `0.009`; R2: `0.999` → `1.000`; AUC: `9.231` → `9.240`; Averaged AUC: `9.231` → `9.240` |
| ipd / auto / Placebo | Summary row removed (no eligible fitted model) |
| component / auto / A+B | Summary row removed (no eligible fitted model) |
| component / auto / Placebo | Summary row removed (no eligible fitted model) |

## F20 isolated against starting code

| Example / model / treatment | Exact displayed changes |
|---|---|
| sample / auto / Placebo | Prediction interval: `-0.009 to 0.009` → `-` |
| sample / auto / DrugA | Prediction interval: `0.560 to 0.561` → `-` |
| sample / auto / DrugB | Prediction interval: `0.414 to 0.427` → `-` |
| sample / auto / DrugC | Prediction interval: `0.533 to 0.563` → `-` |
| sample / log_linear / Placebo | Prediction interval: `-0.602 to 0.602` → `-` |
| sample / log_linear / DrugA | Prediction interval: `0.210 to 0.909` → `-` |
| sample / log_linear / DrugB | Prediction interval: `0.187 to 0.981` → `-` |
| sample / log_linear / DrugC | Prediction interval: `0.318 to 1.007` → `-` |
| antidepressants / auto / Fluoxetine | Prediction interval: `0.297 to 0.297` → `-` |
| antidepressants / auto / Placebo | Prediction interval: `-0.000 to 0.000` → `-` |
| antidepressants / auto / Sertraline | Prediction interval: `0.137 to 0.137` → `-` |
| antidepressants / auto / Paroxetine | Prediction interval: `0.389 to 0.389` → `-` |
| antidepressants / log_linear / Fluoxetine | Prediction interval: `0.008 to 0.579` → `-` |
| antidepressants / log_linear / Placebo | Prediction interval: `-0.190 to 0.190` → `-` |
| antidepressants / log_linear / Sertraline | Prediction interval: `0.082 to 0.405` → `-` |
| antidepressants / log_linear / Paroxetine | Prediction interval: `0.250 to 0.323` → `-` |
| diabetes / auto / Metformin | Prediction interval: `-2.865 to -1.899` → `-` |
| diabetes / auto / Placebo | Prediction interval: `-0.462 to 0.463` → `-` |
| diabetes / auto / Rosiglitazone | Prediction interval: `-1.218 to -0.415` → `-` |
| diabetes / log_linear / Metformin | Prediction interval: `-1.001 to -0.443` → `-` |
| diabetes / log_linear / Placebo | Prediction interval: `-0.296 to 0.296` → `-` |
| diabetes / log_linear / Rosiglitazone | Prediction interval: `-1.329 to -0.778` → `-` |
| pubBias / auto / Active | Prediction interval: `0.390 to 0.390` → `-` |
| pubBias / log_linear / Active | Prediction interval: `-0.000 to 0.000` → `-` |
| vaccine / auto / Placebo | Prediction interval: `0.500 to 0.500` → `-` |
| vaccine / log_linear / Placebo | Prediction interval: `0.000 to 0.000` → `-` |
| diagnostic / auto / RapidAg | Prediction interval: `0.821 to 0.821` → `-` |
| diagnostic / auto / PCR | Prediction interval: `0.974 to 0.974` → `-` |
| diagnostic / log_linear / RapidAg | Prediction interval: `0.000 to 0.000` → `-` |
| diagnostic / log_linear / PCR | Prediction interval: `0.000 to 0.000` → `-` |
| survival / auto / Nivolumab | Prediction interval: `0.000 to 0.000` → `-` |
| survival / log_linear / Nivolumab | Prediction interval: `0.000 to 0.000` → `-` |
| ipd / auto / DrugA | Prediction interval: `-0.004 to 0.118` → `-` |
| ipd / auto / Placebo | Prediction interval: `-0.100 to 0.100` → `-` |
| ipd / log_linear / DrugA | Prediction interval: `-0.788 to 1.234` → `-` |
| ipd / log_linear / Placebo | Prediction interval: `-0.210 to 0.210` → `-` |
| component / auto / A+B | Prediction interval: `0.522 to 0.751` → `-` |
| component / auto / Placebo | Prediction interval: `-0.107 to 0.122` → `-` |
| component / log_linear / A+B | Prediction interval: `0.556 to 0.717` → `-` |
| component / log_linear / Placebo | Prediction interval: `-0.066 to 0.066` → `-` |
