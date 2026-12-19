# SHRINCS

This repository is the staging ground for work on the SHRINCS specification document and accompanying BIPs.

> [!WARNING]
>
> All code and cryptography specified in this repository are highly experimental and subject to change.
>
> Formal security proofs and optimized implementations are forthcoming as future work.


## Templating

The SHRINCS specification in [`SHRINCS.md`](./SHRINCS.md) includes Python reference code and documentation defined inline at [`impl/shrincs.py`](./impl/shrincs.py). We use simple templating to pull Python code and docstrings from `shrincs.py`.

If you wish to make changes to the specification of SHRINCS functions inside of a `<!-- DOC START xyz -->` ... `<!-- DOC END xyz -->` templating envelope, please make the changes directly in `shrincs.py` first, and then run `make template`.

>[!WARNING]
> Running the templating script will overwrite `SHRINCS.md`. Make sure you have saved and committed other important changes first!

```sh
make template
```

A [pre-commit hook](./tools/pre-commit) checks that the staged `SHRINCS.md` matches the staged reference code.
If you use Git's default hooks directory, run this once from the repository root to install the hook for all worktrees.

```sh
hooks_dir="$(git rev-parse --git-common-dir)/hooks"
mkdir -p "$hooks_dir"
cp -i tools/pre-commit "$hooks_dir/pre-commit"
```


## BIP draft

`make bip-shrincs` regenerates the specification, then writes `bips/bip-0363.md` and its auxiliary files under `bips/bip-0363/`.
To propose the draft, copy the contents of `bips/` into the root of a checkout of the BIPS repository and open a pull request.
