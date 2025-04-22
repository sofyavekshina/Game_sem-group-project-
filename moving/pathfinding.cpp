#include <vector>
#include <fstream>
#include <thread>
#include <iostream>
#include <queue>
using namespace std;

vector<vector<int>> graph;
vector<vector<int>> map;
vector<int> used, dis;
queue<int> q;

bool can_add(int i, int j, int n, int m){
    return (! (i < 0 || i >= n || j < 0 || j >= m || map[i][j] == 0));
}

vector<int> add_children(int i, int j, int n, int m){
    vector<int> children;
    if (map[i][j] == 0) return children;
    if (can_add(i - 1, j, n, m)) children.push_back(j + (i - 1) * m);
    if (can_add(i + 1, j, n, m)) children.push_back(j + (i + 1) * m);
    if (can_add(i, j - 1, n, m)) children.push_back(j - 1 + i * m);
    if (can_add(i, j + 1, n, m)) children.push_back(j + 1 + i * m);
    if (can_add(i - 1, j - 1, n, m)) children.push_back(j - 1 + (i - 1) * m);
    if (can_add(i + 1, j - 1, n, m)) children.push_back(j - 1 + (i + 1) * m);
    if (can_add(i - 1, j + 1, n, m)) children.push_back(j + 1 + (i - 1) * m);
    if (can_add(i + 1, j + 1, n, m)) children.push_back(j + 1 + (i + 1) * m);
    return children;
}

void create_graph(){
    map.clear();
    graph.clear();
    ifstream ifile("./passability_map.txt");
    
    int n, m; // n - строк; m - столбцов
    ifile >> n >> m;
    graph.resize(n*m);

    map.resize(n, vector<int>(m));
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            ifile >> map[i][j];
    ifile.close();
    
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            graph[j + i * m] = add_children(i, j, n, m); 
}

int main(){
    create_graph();
    for (int i = 0; i < 3; i++)
        for (int j = 0; j < 3; j++){
            cout << i * 3 + j << ": ";
            for (auto u : graph[i * 3 + j]) cout << u << " ";
            cout << endl;
        }
    return 0;
}