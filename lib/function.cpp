#include <iostream>

#include "function.h"

Function::Function() {}

void Function::print_str(const char* str){
    std::cout << "文字列\"" << str << "\"を出力してください。" << std::endl;
}