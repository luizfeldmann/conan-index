from conan import ConanFile
from conan.tools.scm import Git
from conan.tools.files import copy
from conan.tools.cmake import CMakeToolchain, CMake, cmake_layout, CMakeDeps

class ConanRecipe(ConanFile):
    name = "multipart-parser-c"
    settings = "os", "arch", "compiler", "build_type"

    # We made the CMake lists oursevels, upstream has none
    exports_sources = [
        "CMakeLists.txt" 
    ]

    def source(self):
        sources = self.conan_data["sources"][self.version]

        # Clone repo to src/
        git = Git(self)
        git.clone(url=sources["url"], target="src")

        # Enforce particular commit
        git = Git(self, folder="src")
        git.checkout(sources["commit"])

    def layout(self):
        cmake_layout(self)
    
    def generate(self):
        deps = CMakeDeps(self)
        deps.generate()

        tc = CMakeToolchain(self)
        tc.generate()

    def build(self):
        copy(self, "CMakeLists.txt", src=self.export_sources_folder, dst=self.source_folder)
        
        cmake = CMake(self)
        cmake.configure()
        cmake.build()

    def package(self):
        cmake = CMake(self)
        cmake.install()

    def package_info(self):
        self.cpp_info.libs = [ "multipart-parser-c" ]
