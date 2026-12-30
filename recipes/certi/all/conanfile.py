from conan import ConanFile
from conan.tools.cmake import CMake, CMakeToolchain, cmake_layout
from conan.tools.files import apply_conandata_patches, export_conandata_patches, get


class CertiRecipe(ConanFile):
    # Metadata
    name = "certi"
    package_type = "library"

    # Additional metadata
    license = "MIT"
    description = "CERTI is an Open Source HLA compliant RunTime Infrastructure (RTI)"
    topics = ("HLA", "RTI", "federation")

    # Binary configuration
    settings = "os", "arch", "compiler", "build_type"
    options = {
        "shared": [True, False], 
        "fPIC": [True, False],
    }
    default_options = {
        "shared": False,
        "fPIC": True,
    }

    def config_options(self):
        if self.settings.os == "Windows":
            self.options.rm_safe("fPIC")

    def configure(self):
        if self.options.shared:
            self.options.rm_safe("fPIC")

    def build_requirements(self):
        if self.settings.os == "Windows":
            self.tool_requires("winflexbison/2.5.25")
        else:
            self.tool_requires("bison/3.8.2")
            self.tool_requires("flex/2.6.4")

    def layout(self):
        cmake_layout(self)

    def export_sources(self):
        export_conandata_patches(self)

    def source(self):
        get(
            self,
            **self.conan_data["sources"][self.version],
            destination=self.source_folder,
            strip_root=True,
        )
        apply_conandata_patches(self)

    def generate(self):
        toolchain = CMakeToolchain(self)
        toolchain.variables["CMAKE_CXX_STANDARD"] = 98
        toolchain.generate()

    def build(self):
        cmake = CMake(self)
        cmake.configure(
            variables={
                "BUILD_SHARED": self.options.shared,
                "BUILD_TESTING": False,
                "CMAKE_POLICY_VERSION_MINIMUM": "3.5",
            }
        )
        cmake.build()

    def package(self):
        cmake = CMake(self)
        cmake.install()

    def package_info(self):
        if not self.options.shared:
            self.cpp_info.defines = ["CERTI_STATIC", "HLA_STATIC"]

        self.cpp_info.libs = [
            "RTI-NG",
            "RTI1516",
            "RTI1516e",
            "CERTI",
            "FedTime",
            "FedTime1516",
            "FedTime1516e",
            "HLA",
        ]
