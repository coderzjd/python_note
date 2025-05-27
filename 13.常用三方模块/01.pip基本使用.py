# 1. 安装包
# 安装指定的包
# pip install package_name

# 2. 升级包
# 升级指定的包到最新版本
# pip install --upgrade package_name

# 3. 卸载包
# 卸载指定的包
# pip uninstall package_name

# 4. 查看已安装的包
# 列出当前环境中已安装的所有包及其版本
# pip list

# 5. 查看包的详细信息
# 显示指定包的详细信息，如版本、依赖、安装路径等
# pip show package_name

# 6. 从 requirements 文件安装包
# 从 requirements.txt 文件中列出的包及其版本进行安装
# pip install -r requirements.txt

# 7. 冻结当前环境的包
# 生成 requirements.txt 文件，记录当前环境中的所有包及其版本
# pip freeze > requirements.txt

# 8. 使用镜像源
# 指定使用国内镜像源加速安装
# pip install package_name -i https://pypi.tuna.tsinghua.edu.cn/simple

# 9. 检查包的依赖冲突
# 检查已安装的包是否存在依赖冲突
# pip check

# 10. 创建和激活虚拟环境
# 创建虚拟环境
# python -m venv myenv

# 激活虚拟环境
# source myenv/bin/activate  # Linux/Mac
# myenv\Scripts\activate  # Windows