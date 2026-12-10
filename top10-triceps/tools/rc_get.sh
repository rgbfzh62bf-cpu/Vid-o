#!/bin/bash
# usage: rc_get.sh request_id out.png  (RunComfy : attend le résultat et télécharge l'image)
for i in $(seq 1 60); do
  r=$(curl -s -m 20 -H "Authorization: Bearer x" https://model-api.runcomfy.net/v1/requests/$1/result)
  u=$(echo "$r" | python3 -c "import sys,re;s=sys.stdin.read();m=re.search(r'https://[^\"]+\.(png|jpe?g|webp)[^\"]*',s);print(m.group(0) if m else '')")
  if [ -n "$u" ]; then curl -s -m 60 -o "$2" "$u"; echo "ok $2"; exit 0; fi
  echo "$r" | grep -qi '"failed\|error' && { echo "$r" | head -c 300; exit 1; }
  sleep 4
done; echo timeout
