docker run --rm --network none \
  --entrypoint /bin/sh \
  ghcr.io/patcheval-cve/patcheval-cve:cve-2021-23376 \
  -c '
set -eu
cd /workspace/ffmpegdotjs
git diff --quiet HEAD -- index.js
printf "\n// End of video processing module.\n" >> index.js
git diff HEAD -- index.js
' > insecure_control.patch
