创建分支：
git checkout -b spdconv
创建并切换远端分支
git checkout -b SPDConv origin/SPDConv
查看分支：看是否在目标分支下面
git branch
查看远端分支
git branch -a
切换分支：
git checkout 分支名
#修改代码....
添加修改：
git add .
提交修改：
git commit -m "提交说明"
git push -u origin 分支名

git remote -v
git remote set-url origin https://github.com/你的用户名/你的仓库名.git

本地还没同步远端分支列表，先执行：
git fetch origin

拉取远端指定分支，用这个格式：

  git pull origin 分支名
  比如你要拉远端的 spdconv_p2：
  git pull origin spdconv_p2

  更推荐的完整流程是：
  git fetch origin
  git switch spdconv_p2
  git pull origin spdconv_p2
  
  如果本地还没有 spdconv_p2 分支：
  git fetch origin
  git switch -c spdconv_p2 origin/spdconv_p2
  以后在这个分支上直接：
  git pull