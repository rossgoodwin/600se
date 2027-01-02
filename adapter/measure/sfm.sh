s=$1; shift; cd ./$s; rm -rf db.db* sp; 
colmap feature_extractor --database_path db.db --image_path im "$@" --ImageReader.camera_model OPENCV --SiftExtraction.use_gpu 0 --SiftExtraction.num_threads 1 --SiftExtraction.first_octave 0 --SiftExtraction.max_image_size 2300 --SiftExtraction.max_num_features 5000 --SiftExtraction.peak_threshold 0.003 >ex.log 2>&1
if [ $s = A ]; then M="sequential_matcher --SequentialMatching.overlap 12"; else M="exhaustive_matcher --ExhaustiveMatching.block_size 15"; fi
colmap $M --database_path db.db --SiftMatching.use_gpu 0 --SiftMatching.num_threads 2 > m.log 2>&1
mkdir -p sp; colmap mapper --database_path db.db --image_path im --output_path sp > map.log 2>&1
for d in sp/*; do echo $s $d; colmap model_analyzer --path $d 2>&1 | egrep "Registered|Points|error"; done; echo done $s
