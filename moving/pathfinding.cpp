// Copyright 2025 Vekshina S.A.
#include <vector>
#include <fstream>
#include <thread>
#include <iostream>
#include <queue>
#include <algorithm>
#include <string>
#include <utility>
#include <random>

std::vector<std::vector<int>> graph;
std::vector<std::vector<int>> map;
int n = -1, m = -1;  // n - строк; m - столбцов

int get_random_int(int n) {
    if (n == 0) return -1;
    n--;
    std::random_device rd;
    std::mt19937 gen(rd());
    std::uniform_int_distribution<> dist(0, n);
    return dist(gen);
}

int encode(int x, int y) {
    return y * m + x;
}

std::pair<int, int> decode(int id) {
    return std::make_pair(id % m, id / m);
}

bool can_add(int i, int j, int n, int m) {
    return !(i < 0 || i >= n || j < 0 || j >= m || map[i][j] == 0);
}

std::vector<int> add_children(int i, int j, int n, int m) {
    std::vector<int> children;
    if (map[i][j] == 0)
        return children;

    if (can_add(i - 1, j, n, m))
        children.push_back(encode(j, i - 1));
    if (can_add(i + 1, j, n, m))
        children.push_back(encode(j, i + 1));
    if (can_add(i, j - 1, n, m))
        children.push_back(encode(j - 1, i));
    if (can_add(i, j + 1, n, m))
        children.push_back(encode(j + 1, i));
    if (can_add(i - 1, j - 1, n, m) && map[i][j - 1] && map[i - 1][j])
        children.push_back(encode(j - 1, i - 1));
    if (can_add(i + 1, j - 1, n, m) && map[i][j - 1] && map[i + 1][j])
        children.push_back(encode(j - 1, i + 1));
    if (can_add(i - 1, j + 1, n, m) && map[i][j + 1] && map[i - 1][j])
        children.push_back(encode(j + 1, i - 1));
    if (can_add(i + 1, j + 1, n, m) && map[i][j + 1] && map[i + 1][j])
        children.push_back(encode(j + 1, i + 1));
    return children;
}

void create_graph(std::string file_name) {
    map.clear();
    graph.clear();
    std::ifstream ifile(file_name);

    ifile >> n >> m;
    graph.resize(n * m);

    map.resize(n, std::vector<int>(m));
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            ifile >> map[i][j];
    ifile.close();

    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            graph[encode(j, i)] = add_children(i, j, n, m);
}

std::vector<int> bfs(int start) {
    std::vector<int> used(n * m), distance(n * m, n * m);
    std::queue<int> q;
    q.push(start);
    used[start] = 1;
    distance[start] = 0;
    while (q.size() > 0) {
    int v = q.front();
        q.pop();
        for (auto u : graph[v]) {
            if (used[u])
                continue;
            q.push(u);
            used[u] = 1;
            distance[u] = distance[v] + 1;
        }
    }
    return distance;
}

std::vector<int> get_path(int start, int finish) {
    std::vector<int> distance = bfs(start);
    if (distance[finish] != n * m) {
        std::vector<int> ans;
        ans.push_back(finish);
        if (distance[finish] != 0) {
            //ans.push_back(finish);
            for (int i = distance[finish]; i > 0; i--) {
                for (auto u : graph[finish])
                    if (distance[u] == distance[finish] - 1) {
                        finish = u;
                        break;
                    }
                ans.push_back(finish);
            }
        }
        reverse(ans.begin(), ans.end());
        return ans;
    } else return {-1};
}

int get_random_finish(int start) {
    std::vector<int> distance = bfs(start), can_get;
    for (int i = 0; i < distance.size(); i++)
        if (distance[i] != n * m && i != start)
            can_get.push_back(i);
    int ind = get_random_int(can_get.size());
    if (ind != -1) {
        return can_get[ind];
    } else {
        return ind;
    }
}

int main() {
    std::ifstream ifile("./moving/command.txt");
    std::ofstream oofile("./moving/check.txt");
    while (1) {
        std::string move;
        ifile >> move;
        if (move != "" && move != "\n") {
            if (move == "stop") {
                break;
            } else if (move == "new") {
                create_graph("./moving/passability_map.txt");
            } else if (move == "path") {
                std::ofstream ofile("./moving/path.txt");
                int s, f, s_x, s_y, f_x, f_y;
                ifile >> s_x >> s_y >> f_x >> f_y;
                s = encode(s_x, s_y);
                f = encode(f_x, f_y);
                std::vector<int> path = get_path(s, f);
                if (path[0] == -1) {
                    ofile << "-1\n";
                } else {
                    for (auto el : path) {
                        std::pair<int, int> decoded_el = decode(el);
                        ofile << decoded_el.first << ' ';
                        ofile << decoded_el.second << std::endl;
                    }
                }
                ofile << "end\n";
                ofile.close();
            } else if (move == "finish") {
                std::ofstream ofile("./moving/path.txt");
                int s, s_x, s_y, f;
                ifile >> s_x >> s_y;
                s = encode(s_x, s_y);
                f = get_random_finish(s);
                if (f != -1) {
                    std::pair<int, int> decoded_el = decode(f);
                    ofile << decoded_el.first << ' ';
                    ofile << decoded_el.second << std::endl;
                } else {
                    ofile << -1 << std::endl;
                }
                ofile.close();
            }
            oofile << "finish" << move << std::endl;
        }
        if (ifile.eof()) 
            ifile.clear();  // Сбрасываем EOF-флаг
    }
    ifile.close();
    oofile.close();
    return 0;
}
