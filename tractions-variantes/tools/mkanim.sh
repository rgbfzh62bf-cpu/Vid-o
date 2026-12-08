# séries de poses calées (dessins15) -> cutout -> tone -> hf/assets/p/a_*.png
set -e
W="python3 -I tools/warp.py"
sc(){ # src canvas out mx my s MX MY
 $W $1 $2 dessins15/$3.png "$(python3 -c "print(f'{$4-100},{$5},{$4+100},{$5}')")" "$(python3 -c "print(f'{$7-100*$6},{$8},{$7+100*$6},{$8}')")"; }
C=dessins9/back_mid_a.png
sc dessins14/back_hang_z_a.png $C back0 382.5 99 1.52 370 185
sc dessins14/back_hang_b.png $C back1 367.5 279 1.36 370 185
sc dessins9/back_mid_b.png $C back2 368.5 213 1.083 370 185
sc dessins9/back_mid_a.png $C back3 370 185 1 370 185
C=dessins9/sup_up_a.png
sc dessins14/sup_hang_z_b.png $C sup0r 389.5 167 1.5 364 246
sc dessins14/sup_hang_b.png $C sup1r 343.5 167 1.13 364 246
sc dessins9/sup_up_a.png $C sup2r 364 246 1 364 246
H="python3 -I tools/handfix.py"
$H dessins15/sup0r.png dessins15/sup0.png "165,230,276,60,-1;563,230,276,60,1"
$H dessins15/sup1r.png dessins15/sup1.png "152,230,276,60,-1;576,230,276,60,1"
$H dessins15/sup2r.png dessins15/sup2.png "178,230,276,60,-1;550,230,276,60,1"
$H dessins13/sup_full_up.png dessins15/supfull_up.png "249,178,215,40,-1;487,178,215,40,1"
cp dessins/wide_close.png dessins15/wide0.png; cp dessins13/wide_mid.png dessins15/wide1.png; cp dessins13/wide_up.png dessins15/wide2.png
cp dessins/comm_close.png dessins15/comm0.png; cp dessins13/comm_hang.png dessins15/comm1.png
cp dessins/scap_side.png dessins15/scap0.png; cp dessins13/scap_arch.png dessins15/scap1.png
for n in back0 back1 back2 back3 sup0 sup1 sup2 supfull_up wide0 wide1 wide2 comm0 comm1 scap0 scap1; do
 python3 -I tools/cutout.py dessins15/$n.png /tmp/claude-0/s/321112687137/scratchpad/c.png
 python3 -I tools/tone.py /tmp/claude-0/s/321112687137/scratchpad/c.png hf/assets/p/a_$n.png
done
