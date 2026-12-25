#!/bin/bash
# Fertigen Stand bereitlegen und auf GitHub bringen: release.sh "Nachricht"
set -e; cd /home/claude/dorf; rm -rf out/game; cp -r game out/game; rm -f out/game/package.json; (cd out/game; rm -f ../Zeitfunke.zip; zip -q -r ../Zeitfunke.zip .)
R=/home/claude/urfeuer-claude-ai-sim-game-; rm -rf $R/h $R/b $R/parts.js; cp -r out/game/* $R/; cd $R; git add -A; git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "$1" || true; git push -u origin main 2>&1 | tail -3; git log -1 --format='%h %s'
