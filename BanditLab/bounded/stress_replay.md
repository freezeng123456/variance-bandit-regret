# Stress-panel replay

All 1,344 trajectories and 6,379,632 calls matched replay. The audit checks all eight frozen inputs, every arm, each action digest, and all metrics. Run `python -m bounded.stress_replay` from BanditLab.


| Method | Mean loss | P90 | Worst | Hit share | Last quarter | Switches |
|---|---:|---:|---:|---:|---:|---:|
| Fixed | 0.0848186 | 0.192121 | 0.372589 | 0.381904 | 0.052761 | 2367.5 |
| Pareto | 0.0437663 | 0.090841 | 0.125115 | 0.540188 | 0.024686 | 2038.4 |
| Fresh | 0.0601307 | 0.134463 | 0.218917 | 0.451462 | 0.033293 | 2221.6 |
| Zero | 0.0464236 | 0.105459 | 0.147183 | 0.539556 | 0.025304 | 2115.3 |
| MOSS | 0.0306718 | 0.052227 | 0.107698 | 0.607307 | 0.003217 | 1287.9 |
| Commit | 0.1289999 | 0.427873 | 0.666094 | 0.373994 | 0.128601 | 19.7 |
| Uniform | 0.2211916 | 0.391922 | 0.423420 | 0.102416 | 0.221605 | 4314.6 |


The primary contrast is Zero minus Fixed. Negative differences favor the first method. The first row was specified after the development panel and before the stress outcomes. Intervals use 20,000 paired draws stratified by family.


| Pair | Mean change | 95% interval | Wins/ties/losses | Min | Max |
|---|---:|---:|---:|---:|---:|
| Zero − Fixed | -0.0383950 | [-0.0465248, -0.0306028] | 94/0/2 | -0.17935 | +0.00112 |
| Zero − Pareto | +0.0026573 | [+0.0006103, +0.0046855] | 42/0/54 | -0.03094 | +0.03029 |
| Zero − Fresh | -0.0137071 | [-0.0167492, -0.0109345] | 90/0/6 | -0.08810 | +0.00361 |
| Zero − MOSS | +0.0157518 | [+0.0105267, +0.0208236] | 36/0/60 | -0.03658 | +0.09285 |
| Zero − Commit | -0.0825763 | [-0.1070887, -0.0591481] | 60/0/36 | -0.44931 | +0.08911 |
| Pareto − Fixed | -0.0410524 | [-0.0502455, -0.0321759] | 83/0/13 | -0.20137 | +0.01386 |
| Pareto − MOSS | +0.0130945 | [+0.0087321, +0.0173087] | 33/0/63 | -0.03495 | +0.06718 |


## Family averages and largest changes


| Family | Fixed | Pareto | Fresh | Zero | MOSS | Commit | Uniform |
|---|---:|---:|---:|---:|---:|---:|---:|
| arches | 0.081939 | 0.038359 | 0.055036 | 0.041195 | 0.031097 | 0.156561 | 0.179101 |
| bimodal | 0.113870 | 0.059856 | 0.077360 | 0.063257 | 0.028124 | 0.210565 | 0.353300 |
| binary | 0.098773 | 0.053557 | 0.072629 | 0.056292 | 0.030070 | 0.121226 | 0.295141 |
| binomial | 0.040457 | 0.028002 | 0.036104 | 0.029082 | 0.032303 | 0.042289 | 0.055385 |
| ceiling | 0.048198 | 0.025055 | 0.037965 | 0.025519 | 0.030190 | 0.095330 | 0.099097 |
| complements | 0.125674 | 0.057769 | 0.081691 | 0.063196 | 0.032246 | 0.148029 | 0.345126 |



| Pair | Seed | Family | Calendar | K/T | Difference | Mean loss | Last quarter |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fixed − Pareto | 417906442 | ceiling | retreat/inverting/broad | 3/3373 | -0.01386 | 0.01263/0.02650 | 0.00366/0.00651 |
| Fixed − Pareto | 417907911 | bimodal | exchange/downticks/rough | 48/4211 | +0.20137 | 0.29967/0.09830 | 0.27969/0.03114 |
| Fixed − Fresh | 417908476 | bimodal | retreat/inverting/full | 13/3110 | -0.01623 | 0.09292/0.10915 | 0.04482/0.04902 |
| Fixed − Fresh | 417907911 | bimodal | exchange/downticks/rough | 48/4211 | +0.15311 | 0.29967/0.14656 | 0.27969/0.06702 |
| Fixed − Zero | 417910623 | binomial | shutters/upticks/rough | 6/3110 | -0.00112 | 0.01126/0.01239 | 0.01018/0.01436 |
| Fixed − Zero | 417907911 | bimodal | exchange/downticks/rough | 48/4211 | +0.17935 | 0.29967/0.12032 | 0.27969/0.06031 |
| Fixed − MOSS | 417902713 | arches | retreat/inverting/dust | 48/6077 | -0.03351 | 0.00924/0.04275 | 0.00103/0.00000 |
| Fixed − MOSS | 417907911 | bimodal | exchange/downticks/rough | 48/4211 | +0.24527 | 0.29967/0.05440 | 0.27969/0.00000 |
| Fixed − Commit | 417907346 | bimodal | carousel/downticks/broad | 9/2407 | -0.34507 | 0.11920/0.46427 | 0.02380/0.46484 |
| Fixed − Commit | 417901244 | complements | retreat/inverting/full | 15/2407 | +0.21598 | 0.23780/0.02182 | 0.15975/0.01953 |
| Pareto − Zero | 417903956 | binary | carousel/inverting/full | 11/3787 | -0.03029 | 0.07441/0.10471 | 0.03595/0.06221 |
| Pareto − Zero | 417908363 | bimodal | retreat/upticks/rough | 7/1800 | +0.03094 | 0.08562/0.05468 | 0.01923/0.00224 |
| Zero − MOSS | 417902713 | arches | retreat/inverting/dust | 48/6077 | -0.03658 | 0.00617/0.04275 | 0.00023/0.00000 |
| Zero − MOSS | 417908024 | bimodal | exchange/symmetric/full | 24/2780 | +0.09285 | 0.13502/0.04217 | 0.08939/0.00000 |

