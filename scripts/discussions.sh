#!/bin/sh
# Read PROBE titles or one numbered thread. Match any private evidence locally.
set -eu
export GH_PROMPT_DISABLED=1
if [ "$#" -eq 0 ]; then
  exec gh api graphql --hostname github.com --paginate -f query='
    query($endCursor: String) {
      repository(owner:"kaushalgianchandani", name:"probe") {
        discussions(first:100, after:$endCursor) {
          nodes { number title url }
          pageInfo { hasNextPage endCursor }
        }
      }
    }' --jq '.data.repository.discussions.nodes'
fi

case "$1" in
  ''|0*|*[!0-9]*) echo "Usage: sh scripts/discussions.sh [positive discussion number]" >&2; exit 2 ;;
esac
[ "$#" -eq 1 ] || exit 2
exec gh api graphql --hostname github.com --paginate -F number="$1" -f query='
  query($number: Int!, $endCursor: String) {
    repository(owner:"kaushalgianchandani", name:"probe") {
      discussion(number:$number) {
        title url body
        comments(first:25, after:$endCursor) {
          nodes {
            url body
            replies(first:10) { totalCount nodes { url body } }
          }
          pageInfo { hasNextPage endCursor }
        }
      }
    }
  }' --jq '.data.repository.discussion'
