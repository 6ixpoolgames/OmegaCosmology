# Search and verify the collection

Download the full repository or check out the edition you want. From its root, use Node.js 24. The two commands run offline with no extra packages.

## Search

```sh
node tools/library.mjs find "generative generativity"
```

The search reads Markdown across the wiki, manuscript and research. It matches a literal phrase on one line, ignoring case. Each document appears once with a file path, line number and excerpt. Title matches appear first. The wiki and the manuscript carry different editions of some chapters, so the same argument can appear more than once.

## Verify

```sh
node tools/library.mjs verify
node verify-corpus.mjs
```

The first command checks the byte count and SHA-256 digest of every file listed in [library.json](../library.json). Paths start at the repository root. The catalogue covers the three collections and this directory, plus the repository guides and original verifier. It excludes itself and Git configuration. Extra local files do not affect the check. To establish which version you have, compare the Git commit with the release you intended to obtain.

The second command checks just the original research files against their [research index](../research/index.json). A match establishes file integrity. For mathematical and experimental checks, follow the [replication guide](../REPLICATION.md) and the instructions in each [book edition](../manuscript/README.md).

## Using the index

The `files` array records each relative path, size in bytes and SHA-256 hash. Markdown entries also have a title. Public wiki entries carry their source URL and a format field. The format distinguishes the site's Markdown export, text converted from a rendered article and the link to the interactive graph.

The three collections have separate editorial histories. The dates on individual entries and the edition labels in their paths identify the claims to which an example or objection refers.
