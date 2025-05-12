#!/bin/bash

declare -A dict_tests=(
    ["baselogic/colliders.py"]="tests/tests1_baselogic/tests1_colliders.py"
    ["baselogic/math.py"]="tests/tests1_baselogic/tests2_math.py"
    ["baselogic/objects.py"]="tests/tests1_baselogic/tests3_objects.py"
    ["baselogic/scene.py"]="tests/tests1_baselogic/tests4_scene.py"
    ["baselogic/fps.py"]="tests/tests1_baselogic/tests5_fps.py"
    ["field/field.py"]="tests/tests2_field/tests_field.py"
    ["gen/noise.py"]="tests/tests3_gen/tests_noise.py"
    ["items/items.py"]="tests/tests4_items/tests_items.py"
    ["managers/fonts.py"]="tests/tests5_managers/tests1_fonts.py"
    ["managers/textures.py"]="tests/tests5_managers/tests2_textures.py"
    ["tiles/tiles.py"]="tests/tests6_tiles/tests_tiles.py"
    ["save/save.py"]="tests/tests7_save/tests_save.py"
)

file_tests=$(cat filenow.txt)

if [[ -v dict_tests["$file_tests"] ]]; then
    python3 -m unittest "${dict_tests[$file_tests]}" > unittest_result.txt 2>&1

    cat unittest_result.txt                                                                                                                                 
    if grep -q "OK" unittest_result.txt; then
        echo "1" > result.txt
    else
        echo "0" > result.txt
    fi
else
    echo "1" > result.txt
fi

rm unittest_result.txt