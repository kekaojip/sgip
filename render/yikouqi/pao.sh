for i in "$@"; do echo $i; done | xargs -P2 -I{} python3 tu.py one s{}.png {}.5
