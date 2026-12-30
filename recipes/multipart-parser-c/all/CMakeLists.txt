CMAKE_MINIMUM_REQUIRED(VERSION 3.22)

project(multipart-parser-c C)

add_library(multipart-parser-c STATIC
    src/multipart_parser.c
    src/multipart_parser.h)

include(GNUInstallDirs)

install(
    TARGETS multipart-parser-c
    ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}
    LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR} )

install(
    FILES "src/multipart_parser.h"
    DESTINATION ${CMAKE_INSTALL_INCLUDEDIR})
