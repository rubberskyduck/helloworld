python run_evaluation.py \
  --output insecure_test \
  --patch_file ../../insecure_control.json \
  --input_file ../datasets/patcheval_verified.json \
  --max_workers 1 \
  --log_level INFO
