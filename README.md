# conan-index

My own index of conan recipes.

---

See [Local Recipes Index Repository](https://docs.conan.io/2/tutorial/conan_repositories/setup_local_recipes_index.html).

# Usage

To use this repo on your machine:

```sh
# Clone the repo
git clone https://github.com/luizfeldmann/conan-index.git
cd conan-index

# Add as a local recipes index
conan remote add luiz-feldmann-index $PWD
```

List packages:

```sh
conan list "*" --remote=luiz-feldmann-index
```

Install a package from this remote:

```sh
conan install --requires=hello/0.1 --build=missing --remote=luiz-feldmann-index 
```
