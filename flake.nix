{
  description = "Python development environment for my bachelor thesis";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = {
    self,
    nixpkgs,
  }: let
    supportedSystems = ["x86_64-linux" "aarch64-linux" "x86_64-darwin" "aarch64-darwin"];
    forEachSupportedSystem = f:
      nixpkgs.lib.genAttrs supportedSystems (system:
        f {
          pkgs = import nixpkgs {inherit system;};
        });
  in {
    devShells = forEachSupportedSystem ({pkgs}: {
      default = pkgs.mkShell {
        # venvDir = ".venv";
        packages = with pkgs;
          [python313]
          ++ (with pkgs.python313Packages; [
            python-dotenv
            openai
            ipykernel
            jupyterlab
            matplotlib
            numpy
            pandas
            seaborn
            networkx
            scipy
            scikitlearn
          ]);
      };
    });
  };
}
