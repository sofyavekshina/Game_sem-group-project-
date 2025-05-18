// Copyright 2025 Vekshina S.A.
#include <cmath>
#include <vector>
#include <iostream>
#include <fstream>
#include <string>
#include <thread>

class AbstractFunction {
    /*класс функции*/
 protected:
    std::vector<double> arg;
    double action();
 public:
    AbstractFunction();
    ~AbstractFunction();
    double get(std::vector<double> arg);
};
AbstractFunction::AbstractFunction() {}
AbstractFunction::~AbstractFunction() {
    arg.~vector();
    // cout << "goodbye";
}
double AbstractFunction::get(std::vector<double> arg) {
    /*получение резульата функции*/
    return this->action();
}
double AbstractFunction::action() {
    return 0.1;
}

class ReproductionFunction : AbstractFunction {
    /*функция самовоспроизведения населения*/
 protected:
    std::vector<double> arg;
    double action();
 public:
    ReproductionFunction();
    double get(double x);
};
double ReproductionFunction::action() {
    /*  первый аргумент - коэффициент k
        второй аргумент - коэффициент m
        третий аргумент - x*/
    double k = this->arg[0], m = this->arg[1], x = this->arg[2];
    return k * (1 - pow(x, 2)) / (1 + m * pow(x, 3));
}
ReproductionFunction::ReproductionFunction() {
    this->arg.push_back(0.7);
    this->arg.push_back(50);
}
double ReproductionFunction::get(double x) {
    if (!(0 <= x && x <= 1))
        throw std::invalid_argument("x must be [0;1]");
    this->arg.push_back(x);
    double ans = this->action();
    this->arg.pop_back();
    return ans;
}

class AggressionFunction : AbstractFunction {
    /*функция агрессии населения*/
 protected:
    std::vector<double> arg;
    double action();
 public:
    AggressionFunction();
    double get(double x, double a);
};
double AggressionFunction::action() {
    /*  первый аргумент - коэффициент b
        второй аргумент - коэффициент a
        третий аргумент - x*/
    double b = this->arg[0], a = this->arg[1], x = this->arg[2];
    return x + a * sin(b * x);
}
AggressionFunction::AggressionFunction() {
    this->arg.push_back(5);
}
double AggressionFunction::get(double x, double a) {
    if (!(0 <= x && x <= 1))
        throw std::invalid_argument("x must be [0;1]");
    if (!(0 <= a && a <= 0.6))
        throw std::invalid_argument("a must be [0;0.6]");
    this->arg.push_back(a);
    this->arg.push_back(x);
    double ans = this->action();
    this->arg.pop_back();
    this->arg.pop_back();
    return ans;
}

int main() {
    std::ifstream ifile("./mushrooms/command.txt");
    std::ofstream ofile("./mushrooms/value.txt");
    while (1) {
        std::string move;
        ifile >> move;
        if (move != "" && move != "\n") {
            if (move == "stop") {
                break;
            } else if (move == "add") {
                ReproductionFunction r;
                double x;
                ifile >> x;
                ofile << r.get(x) << std::endl;
            } else if (move == "agg") {
                AggressionFunction r;
                double a, x;
                ifile >> a >> x;
                ofile << r.get(x, a) << std::endl;
            }
        }
        if (ifile.eof()) {
            ifile.clear();  // Сбрасываем EOF-флаг
        }
    }
    ifile.close();
    ofile.close();
    return 0;
}
