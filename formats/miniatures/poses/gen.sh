#!/bin/bash
# gen.sh name "prompt"
B=https://black-forest-labs-flux-1-schnell.hf.space
id=$(curl -s -X POST $B/gradio_api/call/infer -H 'Content-Type: application/json' -d "$(python3 -c "import json,sys;print(json.dumps({'data':[sys.argv[1],7,False,768,1344,4]}))" "$2")" | python3 -c "import json,sys;print(json.load(sys.stdin)['event_id'])")
out=$(curl -s -N $B/gradio_api/call/infer/$id)
url=$(echo "$out" | grep '^data:' | tail -1 | python3 -c "import json,sys;d=json.loads(sys.stdin.read()[5:]);print(d[0]['url'])" 2>/dev/null)
[ -n "$url" ] && curl -s -o bg/$1.webp "$url" && echo "$1 ok" || echo "$1 FAIL: $(echo $out|head -c 300)"
