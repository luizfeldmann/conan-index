// Test includes
#include <multipart_parser.h>

int main()
{
    multipart_parser_settings callbacks;
    multipart_parser* parser = multipart_parser_init("boundary", &callbacks);
    multipart_parser_free(parser);

    return 0;
}
