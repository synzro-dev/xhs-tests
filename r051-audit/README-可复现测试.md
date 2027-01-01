# R05.1 可复现测试
干净目录复制本包后：
  pip install -r requirements.txt
  GATE_PROD_DIR=$PWD/production GATE_TEST_LOGS=$PWD/test-logs python3 tests/r051_tests.py
相对路径、无本机绝对路径依赖；测试密钥临时生成(scope=test)不入包、不复用生产私钥。
