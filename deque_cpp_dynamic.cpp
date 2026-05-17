/*
 * Модуль реализации дека на C++ с динамической памятью
 * Компиляция: g++ -shared -fPIC -o deque_dynamic.so deque_cpp_dynamic.cpp
 * Windows: g++ -shared -o deque_dynamic.dll deque_cpp_dynamic.cpp
 */

#include <cstring>

struct Node {
    int data;
    Node* prev;
    Node* next;
    
    Node(int val) : data(val), prev(nullptr), next(nullptr) {}
};

class Deque {
private:
    Node* head;
    Node* tail;
    int size;
    
public:
    Deque() : head(nullptr), tail(nullptr), size(0) {}
    
    ~Deque() {
        clear();
    }
    
    bool isEmpty() const {
        return head == nullptr;
    }
    
    void pushFront(int value) {
        Node* newNode = new Node(value);
        
        if (isEmpty()) {
            head = tail = newNode;
        } else {
            newNode->next = head;
            head->prev = newNode;
            head = newNode;
        }
        size++;
    }
    
    void pushBack(int value) {
        Node* newNode = new Node(value);
        
        if (isEmpty()) {
            head = tail = newNode;
        } else {
            newNode->prev = tail;
            tail->next = newNode;
            tail = newNode;
        }
        size++;
    }
    
    int popFront() {
        if (isEmpty()) {
            return -999999; // Ошибка
        }
        
        int value = head->data;
        Node* temp = head;
        
        if (head == tail) {
            head = tail = nullptr;
        } else {
            head = head->next;
            head->prev = nullptr;
        }
        
        delete temp;
        size--;
        return value;
    }
    
    int popBack() {
        if (isEmpty()) {
            return -999999; // Ошибка
        }
        
        int value = tail->data;
        Node* temp = tail;
        
        if (head == tail) {
            head = tail = nullptr;
        } else {
            tail = tail->prev;
            tail->next = nullptr;
        }
        
        delete temp;
        size--;
        return value;
    }
    
    void getAll(int* buffer, int& count) {
        count = 0;
        Node* current = head;
        
        while (current != nullptr) {
            buffer[count++] = current->data;
            current = current->next;
        }
    }
    
    int getSize() const {
        return size;
    }
    
    void clear() {
        while (head != nullptr) {
            Node* temp = head;
            head = head->next;
            delete temp;
        }
        tail = nullptr;
        size = 0;
    }
};

// Глобальный экземпляр
static Deque* deque = nullptr;

// Экспортируемые функции
extern "C" {
    
    void init_deque() {
        if (deque != nullptr) {
            delete deque;
        }
        deque = new Deque();
    }
    
    void push_front(int value) {
        if (deque == nullptr) {
            init_deque();
        }
        deque->pushFront(value);
    }
    
    void push_back(int value) {
        if (deque == nullptr) {
            init_deque();
        }
        deque->pushBack(value);
    }
    
    int pop_front() {
        if (deque == nullptr) {
            return -999999;
        }
        return deque->popFront();
    }
    
    int pop_back() {
        if (deque == nullptr) {
            return -999999;
        }
        return deque->popBack();
    }
    
    int is_empty() {
        if (deque == nullptr) {
            return 1;
        }
        return deque->isEmpty() ? 1 : 0;
    }
    
    int get_size() {
        if (deque == nullptr) {
            return 0;
        }
        return deque->getSize();
    }
    
    void get_all(int* buffer, int* count) {
        if (deque == nullptr) {
            *count = 0;
            return;
        }
        deque->getAll(buffer, *count);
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