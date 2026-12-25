#!/bin/bash
# Arbeitsstand sichern: sichern.sh "Text"
cd /home/claude/dorf; git add -A; git commit -qm "${1:-Arbeitsstand}" || true
U=$(git -C /home/claude/urfeuer-claude-ai-sim-game- remote get-url origin); B=/tmp/arbeitsstand; rm -rf $B; mkdir $B; git archive HEAD | tar x -C $B; rm -f $B/t/*.png $B/t/*.jpg; cd $B; git init -q; git add -A; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "${1:-Arbeitsstand}"; git push -qf "$U" HEAD:refs/heads/arbeitsstand 2>&1 | tail -2; echo gesichert
