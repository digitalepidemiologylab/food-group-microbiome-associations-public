#!/bin/bash
# Set GRAPHLAN_DIR to your GraPhlAn checkout (https://github.com/biobakery/graphlan)
set -euo pipefail
path_to_graphlan="${GRAPHLAN_DIR:?set GRAPHLAN_DIR to the folder containing graphlan.py}"

# Run GraPhlAn commands using the variable
${path_to_graphlan}/graphlan_annotate.py --annot nutrition_features_annotations.txt nutrition_features_tree.txt nutrition_features_tree_annotated.xml
${path_to_graphlan}/graphlan.py nutrition_features_tree_annotated.xml nutrition_features_importance_plot.png --dpi 300 --size 8
