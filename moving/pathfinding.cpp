#include <vector>
#include <fstream>
#include <thread>
#include <iostream>
#include <queue>
#include <algorithm>
using namespace std;

vector<vector<int>> graph;
vector<vector<int>> map;
int n = -1, m = -1; // n - строк; m - столбцов

int encode (int x, int y){
    return y * m + x;
}

pair<int, int> decode (int id){
    return make_pair(id % m, id / m);
}

bool can_add(int i, int j, int n, int m){
    return (! (i < 0 || i >= n || j < 0 || j >= m || map[i][j] == 0));
}

vector<int> add_children(int i, int j, int n, int m){
    vector<int> children;
    if (map[i][j] == 0) return children;
    if (can_add(i - 1, j, n, m)) children.push_back(encode(j, i - 1));
    if (can_add(i + 1, j, n, m)) children.push_back(encode(j, i + 1));
    if (can_add(i, j - 1, n, m)) children.push_back(encode(j - 1, i));
    if (can_add(i, j + 1, n, m)) children.push_back(encode(j + 1, i));
    if (can_add(i - 1, j - 1, n, m) && map[i][j - 1] && map[i - 1][j]) children.push_back(encode(j - 1, i - 1));
    if (can_add(i + 1, j - 1, n, m) && map[i][j - 1] && map[i + 1][j]) children.push_back(encode(j - 1, i + 1));
    if (can_add(i - 1, j + 1, n, m) && map[i][j + 1] && map[i - 1][j]) children.push_back(encode(j + 1, i - 1));
    if (can_add(i + 1, j + 1, n, m) && map[i][j + 1] && map[i + 1][j]) children.push_back(encode(j + 1, i + 1));
    return children;
}

void create_graph(string file_name){
    map.clear();
    graph.clear();
    ifstream ifile(file_name);
    
    ifile >> n >> m;
    graph.resize(n*m);

    map.resize(n, vector<int>(m));
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            ifile >> map[i][j];
    ifile.close();
    
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            graph[encode(j, i)] = add_children(i, j, n, m); 
}

vector<int> get_path(int start, int finish){
    vector<int> used(n * m), distance(n * m, n * m);
    queue<int> q;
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
	if (distance[finish] != n * m) {
		vector<int> ans;
		if (distance[finish] != 0) {
			ans.push_back(finish);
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
	}
	else
		return {-1};
}

int main(){
    ifstream ifile("./command.txt");
    while (1){
        string move;
        ifile >> move;
        if (move != "" && move != "\n"){
            //cout << move << endl;
            if (move == "stop") break;
            else if (move == "new"){
                create_graph("./passability_map.txt");
            }
            else if (move == "path"){
                ofstream ofile("./path.txt");
                int s, f, s_x, s_y, f_x, f_y;
                ifile >> s_x >> s_y >> f_x >> f_y;
                s = encode(s_x, s_y);
                f = encode(f_x, f_y);
                vector<int> path = get_path(s, f);
                if (path[0] == -1){
                    ofile << "-1\n";
                }
                else{
                    for (auto el : path) {
                        pair<int, int> decoded_el = decode(el);
                        ofile << decoded_el.first << ' ' << decoded_el.second << endl;
                    }
                }
                ofile << "end\n";
                ofile.close();
            }
        }
        if (ifile.eof()) {
            ifile.clear();  // Сбрасываем EOF-флаг
        }
    }
    ifile.close();
    cout << 0;
    return 0;
}