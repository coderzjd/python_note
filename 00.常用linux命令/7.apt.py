# apt: 是基于Debian系统的包管理工具，用于安装、更新和管理软件包

# 更新软件包列表
# 示例：sudo apt update  # 更新本地软件包索引，确保安装的软件包是最新的

# 升级系统中的所有软件包
# 示例：sudo apt upgrade  # 升级系统中所有已安装的软件包到最新版本

# 安装软件包
# 示例：sudo apt install package_name  # 安装名为package_name的软件包
# 示例：sudo apt install package1 package2  # 同时安装多个软件包

# 卸载软件包
# 示例：sudo apt remove package_name  # 卸载名为package_name的软件包，但保留配置文件
# 示例：sudo apt purge package_name  # 卸载软件包并删除其配置文件

# 搜索软件包
# 示例：apt search keyword  # 搜索包含keyword的软件包

# 显示软件包的详细信息
# 示例：apt show package_name  # 显示名为package_name的软件包的详细信息

# 清理不再使用的依赖包
# 示例：sudo apt autoremove  # 自动清理不再需要的依赖包

# 修复损坏的软件包
# 示例：sudo apt install -f  # 修复损坏的软件包

# 清理本地缓存的软件包文件
# 示例：sudo apt clean  # 清理本地缓存的.deb文件
# 示例：sudo apt autoclean  # 清理不再需要的旧版本软件包文件

# 列出已安装的软件包
# 示例：dpkg -l  # 列出系统中所有已安装的软件包（apt是基于dpkg的高级工具）