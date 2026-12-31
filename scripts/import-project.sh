#!/usr/bin/env bash
# Run with a GitHub CLI account that can edit rehanhsn's Project 4.
set -euo pipefail
owner=rehanhsn
project=4
gh project view "$project" --owner "$owner" --format json --jq '.url'
for number in 8 2 3 1 4 7 6 5; do
  url="https://github.com/$owner/Making-2nd/issues/$number"
  echo "Adding $url"
  gh project item-add "$project" --owner "$owner" --url "$url"
done
