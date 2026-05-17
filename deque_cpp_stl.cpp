/*
 * Модуль реализации дека на C++ с использованием STL
 * Компиляция: g++ -shared -fPIC -o deque_stl.so deque_cpp_stl.cpp
 * Windows: g++ -shared -o deque_stl.dll deque_cpp_stl.cpp
 */

#include <deque>

// Глобальный дек STL
static std::deque<int>* deque = nullptr;

extern "C" {
    
    void init_deque() {
        if (deque != nullptr) {
            delete deque;
        }
        deque = new std::deque<int>();
    }
    
    void push_front(int value) {
        if (deque == nullptr) {
            init_deque();
        }
        deque->push_front(value);
    }
    
    void push_back(int value) {
        if (deque == nullptr) {
            init_deque();
        }
        deque->push_back(value);
    }
    
    int pop_front() {
        if (deque == nullptr || deque->empty()) {
            return -999999;
        }
        int value = deque->front();
        deque->pop_front();
        return value;
    }
    
    int pop_back() {
        if (deque == nullptr || deque->empty()) {
            return -999999;
        }
        int value = deque->back();
        deque->pop_back();
        return value;
    }
    
    int is_empty() {
        if (deque == nullptr) {
            return 1;
        }
        return deque->empty() ? 1 : 0;
    }
    
    int get_size() {
        if (deque == nullptr) {
            return 0;
        }
        return static_cast<int>(deque->size());
    }
    
    void get_all(int* buffer, int* count) {
        if (deque == nullptr) {
            *count = 0;
            return;
        }
        
        *count = deque->size();
        for (size_t i = 0; i < deque->size(); i++) {
            buffer[i] = (*deque)[i];
        }
    }
    
    void clear_deque() {
        if (deque != nullptr) {
            deque->clear();
        }
    }
    
    void destroy_deque() {
        if (deque != nullptr) {
            delete deque;
            deque = nullptr;
        }
    }
}