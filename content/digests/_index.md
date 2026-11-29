+++
title = "arXiv digests & reading list"
# Unlisted: the address is set in hugo.toml ([permalinks], "digests").
# Nothing on the public site links here; menus, lists, RSS and the sitemap skip it,
# and every page carries <meta name="robots" content="noindex">.
noindex = true
outputs = ["html"]
[build]
  list = "never"
[sitemap]
  disable = true

# Same treatment for every page below this one (digests, summaries, reading list, papers).
[[cascade]]
  outputs = ["html"]
  [cascade.params]
    noindex = true
  [cascade.build]          # all three keys are needed: a partial map un-renders adapter pages
    list = "never"
    render = "always"
    publishResources = true
  [cascade.sitemap]
    disable = true
+++
