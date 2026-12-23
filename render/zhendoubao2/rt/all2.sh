cd ~/w/rt; r(){ ./$1 /root/w/G/$1$2.bin $3 8 $2; echo $1$2 $(date +%T); }
( r hall 5 960; r hall 2 1280; r hall 1 1280; r study 1 960; r car 0 960; r car 11 960; r dan 1 1280; r car 10 1440; r study 0 1920; r study 3 1920; r field 0 1920; r wall 0 1920; r dune 0 1920; r dan 0 1920; r car 1 1920; r mod 0 1920; r hall 4 1920; echo DONE ) > /root/w/G/log 2>&1
