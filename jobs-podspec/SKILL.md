---
name: jobs-podspec
description: 当任务涉及 CocoaPods、Podfile / Podfile.deps 书写与对齐、Podspec、source_files、public_header_files、resource_bundles、xcconfig、JobsPodspecKit.rb、本地 Pod 发布配置、JobsByPods 到 JobsProds 的依赖同步，或 iOS 的 pod install / Xcode 挂载脚本及 README 同步时使用。
---

# Jobs [**CocoaPods**](https://cocoapods.org/) [**Podspec**](https://guides.cocoapods.org/syntax/podspec.html) 规范

![Jobs出品，必属精品](https://picsum.photos/1500/400)

<!-- jobs-toc:start -->
<!-- jobs-toc:source {"v":2,"token":"[toc]"} -->
<details>
<summary>📚 目录（点击展开 / 收起）</summary>

- [🔥 前言](#%E5%89%8D%E8%A8%80)
- [一、CocoaPods Podspec 文件（\*.podspec）](#podspec-conventions)
  - [1.1、适用范围](#podspec-applicability)
  - [1.2、整体结构](#podspec-structure)
  - [1.3、基础信息与 source](#podspec-metadata-source)
  - [1.4、入口头文件 / Core / Support](#podspec-core-support)
  - [1.5、资源、排除与依赖](#podspec-resources-dependencies)
    - [1.5.1、Pod 依赖默认使用最新兼容稳定版](#pod-version-policy)
  - [1.6、xcconfig 与校验](#podspec-xcconfig-validation)
    - [1.6.1、Podfile / Podfile.deps 解耦、展示与脚本边界](#podfile-dependencies)
    - [1.6.2、iOS 安装与构建挂载脚本的 README 强制同步](#ios-script-readme-sync)
    - [1.6.3、Pod Install 与 Pod Update 四类入口联动](#ios-pod-entry-pairing)
  - [1.7、JobsPodspecKit.rb / 样例 \*.podspec 蒸馏规则](#podspec-kit-template)

</details>
<!-- jobs-toc:end -->

---

## 🔥 <span id="前言">前言</span>

> 本技能由 `💻JobsCodexConfigs/AGENTS.md` 拆分而来，保留原有 Jobs 工作规范。只有当前任务命中本技能描述时才加载本文件，避免把所有细则长期塞进全局上下文。

## 一、<span id="podspec-conventions">[**CocoaPods**](https://cocoapods.org/) Podspec 文件（`*.podspec`）</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

### 1.1、<span id="podspec-applicability">适用范围</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 追溯规范来源或复用原始 Podspec 样例时，必须先读取同目录附件 [项目路径与同步映射](./项目路径与同步映射.md#podspec-origin)，再按下列现行适用范围和同类 Pod 写法处理。
- 适用于 Jobs 本地管理的 [**Objective-C**](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/ProgrammingWithObjectiveC/Introduction/Introduction.html) Pods、`Extra` 扩展 Pods、聚合 Pods，以及 `ManualByOCPods@Pods` 下手动托管的第三方 Pods。
- 新增或升级 podspec 时，先看同类 Pod 的现有写法，再按本规范收口。不要凭空换一套 [**CocoaPods**](https://cocoapods.org/) 风格。

### 1.2、<span id="podspec-structure">整体结构</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 自研 Pod / Extra Pod 优先使用同目录 `JobsPodspecKit.rb`：

  ```ruby
  require_relative 'JobsPodspecKit'

  Pod::Spec.new do |spec|
    support_context = JobsPodspecKitForPodName.build_support_context(
      podspec_dir: File.expand_path(File.dirname(__FILE__)),
      support_dir: 'Support',
      support_dependencies: []
    )

    # spec 元信息
    # source / platform / Core / Support / dependencies / xcconfig
  end
  ```

- 字段顺序优先保持稳定：`require_relative`、`support_context`、`name`、`version`、`summary`、`description`、`homepage`、`license`、`author`、`platform`、`requires_arc`、`source`、根入口文件、真实 `Core` / `Support`、`default_subspecs`（仅确实对外提供 subspec API 时）、`exclude_files`、`frameworks`、`dependency`、`xcconfig`。
- 字段对齐按现有风格即可：

  ```ruby
  spec.name             = 'JobsBaseUI'
  spec.version          = '1.0.0'
  spec.summary          = 'Base UI component library for Jobs projects.'
  spec.platform         = :ios, '12.0'
  spec.requires_arc     = true
  spec.source           = { :path => '.' }
  ```

### 1.3、<span id="podspec-metadata-source">基础信息与 `source`</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 自研 Pod 的 `homepage` 可以使用 `https://example.local/PodName`；已经有真实 [**Git**](https://git-scm.com/) 地址的 Pod 保留真实地址。
- 自研 Pod 作者默认：`spec.author = { 'Jobs' => 'lg295060456@gmail.com' }`。
- 第三方 Manual Pod 保留原作者、原 homepage、原 license；只做本地托管适配，不抹掉来源信息。
- [**iOS**](https://www.apple.com/ios/) 最低版本默认：`spec.platform = :ios, '12.0'`。
- Objective-C Pod 默认：`spec.requires_arc = true`。
- 本地管理的 Pod 默认：`spec.source = { :path => '.' }`。
- 需要模拟远程 tag 或聚合仓库时，才使用：`spec.source = { :git => "file://#{__dir__}", :tag => spec.version.to_s }`。
- 第三方 Manual Pod 如果保留上游源码声明，可以继续使用：`spec.source = { :git => 'https://github.com/owner/repo.git', :tag => spec.version.to_s }`。

### 1.4、<span id="podspec-core-support">入口头文件 / `Core` / `Support`</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 有根入口头文件时，根层暴露入口头，并让真实 `Core/` 目录在根级直接参与源码 / 公开头声明：

  ```ruby
  spec.source_files        = [
    'PodName.h',
    'Core/**/*.{h,m,mm}'
  ]
  spec.public_header_files = [
    'PodName.h',
    'Core/**/*.h'
  ]
  ```

- 没有根入口头时，也优先在根级直接映射真实 `Core/`：

  ```ruby
  spec.source_files        = 'Core/**/*.{h,m,mm}'
  spec.public_header_files = 'Core/**/*.h'
  ```

- `Core` 是磁盘真实目录，不要再用 `spec.subspec 'Core'` 包住 `Core/**/*`，否则 [**Xcode**](https://developer.apple.com/xcode) 的 `Development Pods` 容易展示成 `Core/Core`。出现双层 `Core` 时，先确认磁盘上是否误套 `Core/Core`；磁盘正常则修正 podspec 的 `source_files` / `public_header_files` / `resources`，让 Pod 根级直接映射真实 `Core/`。
- 只有确实需要对外暴露 `PodName/Core` 这种 subspec API 时，才允许创建 `spec.subspec 'Core'`；创建后必须执行 `pod install` 并确认 `Development Pods > PodName` 下不会出现 `Core/Core`。
- 有 `Support` 目录时，自研 Pod 优先用 `JobsPodspecKitForPodName.add_support_subspec(spec, support_context)` 镜像真实目录。
- `Core` 依赖 `Support` 时，如果使用 subspec，优先使用 `JobsPodspecKitForPodName.add_dynamic_support_dependencies(ss, spec, support_context)`；如果根级直接映射 `Core/`，则把需要的 `Support` 依赖加在 `spec` 根级。
- 如果某个 Support 子路径必须显式依赖，可以只补最小必要项，例如 `ss.dependency 'JobsOCDefs/Support/UIKit'`。

### 1.5、<span id="podspec-resources-dependencies">资源、排除与依赖</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 源码扩展默认覆盖 `h,m,mm`。
- 资源扩展默认覆盖 `png,jpg,jpeg,gif,webp,svg,pdf,json,plist,bundle,xib,nib,storyboard,xcassets,strings,stringsdict,ttf,otf,mp4,aiff`。
- `source_files` 只匹配源码和头文件；图片、xib、bundle、json、plist 等进入 `resources`，不要混在源码 glob 里。
- 自建 Pod 的非代码资源统一放在与 `Core` 平级的真实 `Resource` 文件夹里；`Resource` 按需创建，没有资源的 Pod 不创建空目录。不要继续使用 Pod 根目录、`Core`、`Support`、`Resources` 或 `resources` 承载图片、`*.bundle`、声音、`*.json`、`*.xcprivacy` 等资源。
- 自研 Pod 优先调用 `JobsPodspecKitForPodName.apply_standard_exclude_files(spec)`。
- Manual Pod 没有 `JobsPodspecKit` 时，要手写完整排除清单，至少覆盖 [**macOS**](https://www.apple.com/macos/) 垃圾文件、Git / [**SVN**](https://subversion.apache.org/)、[**CocoaPods**](https://cocoapods.org/)、[**Xcode**](https://developer.apple.com/xcode/)、Demo / Example / Test、文档截图、CI / 临时 / 压缩包。
- `frameworks` 使用数组，按现有 Jobs 风格多行写。
- 依赖优先一行一个，放在 `frameworks` 后或对应 subspec 内，版本声明执行 [Pod 依赖版本策略](#pod-version-policy)。
- 聚合 Pod 依赖很多时，可以先定义 `common_dependencies`，再用 lambda 统一添加。

#### 1.5.1、<span id="pod-version-policy">Pod 依赖默认使用最新兼容稳定版</span>

- 适用于 iOS 的 OC 新旧、Swift UIKit、SwiftUI 基础工程和 `JobsProds` 的 iOS 工程。Jobs 自维护的 `Podfile`、`Podfile.deps`、podspec 的 `dependency`（含 subspec）默认只声明 Pod 或 subspec 名称，例如 `pod 'Realm'`、`spec.dependency 'SnapKit'`。由 CocoaPods 按部署目标、发布源和依赖图解析可用的最新兼容稳定版本。
- 只有实际存在源代码 API、ABI、供应商 SDK／插件、工具链或可复现的集成兼容限制时，才写最窄的必要版本范围。声明旁注明受影响的 API 或依赖组合及依据，升级条件消失时移除约束。仍调用 `LOTAnimationView` 等旧 Objective-C 接口的项目可保留 `pod 'lottie-ios', '~> 2.5.3'`。Lottie 3.0 已改用 Swift 实现和新接口。[Lottie 3.0 上游说明](https://github.com/airbnb/lottie-ios/blob/3.0.0/README.md)
- 保留实际需要的 `:path`、`:git`、私有源、subspec、模块化头和测试配置。普通公开依赖禁止以固定版本 tag 或 commit 绕开此规则。自建 Pod 的 `spec.version`、最低系统版本和外部 SDK 的明确兼容元数据继续按其各自用途维护。生成产物、人工引入或供应商源码遵循所有权边界。
- `Podfile.lock` 由 CocoaPods 生成并记录实际解析版本。常规安装复用锁文件，需要追新时使用 `pod update <Pod名>` 对目标依赖重新解析，既有锁文件和工程生成物通过工具正常更新。按受影响项目验证解析、构建及关键调用，交付区分「声明已放开」与「依赖已升级并验证」。[CocoaPods 安装和更新说明](https://guides.cocoapods.org/using/pod-install-vs-update.html)

### 1.6、<span id="podspec-xcconfig-validation">`xcconfig` 与校验</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 自研 Pod 默认使用 `JobsPodspecKitForPodName.apply_standard_xcconfig(spec)`。
- 标准配置应包含 `DEFINES_MODULE`、`HEADER_SEARCH_PATHS`、`CLANG_ALLOW_NON_MODULAR_INCLUDES_IN_FRAMEWORK_MODULES`。
- 只有确实需要链接 Objective-C Category 时，才补 `'OTHER_LDFLAGS' => '$(inherited) -ObjC'`。
- 如果某个 Pod 头文件搜索路径必须收窄，可以像 `JobsAPIs` 一样显式指定 `Core` / `Support`，不要无脑扩大。
- podspec 注释同样精简扼要，只解释目录策略、动态 Support、风险依赖、特殊 xcconfig。
- 需要校验时优先使用：

  ```shell
  pod lib lint PodName.podspec --allow-warnings --verbose
  ```

- 本地集成排查优先：

  ```shell
  pod install --no-repo-update
  ```

- 如果当前机器环境不适合实际执行 `pod`，至少做 [**Ruby**](https://www.ruby-lang.org) 语法检查：

  ```shell
  ruby -c PodName.podspec
  ```

- 修改 podspec 后要重点检查：`spec.name` 是否和文件名一致、入口头是否真实存在、`Core` / `Support` glob 是否命中、依赖是否形成循环、资源是否被错误放进 `source_files`。
- 但凡修改 podspec 或本地 Pod 的依赖 / 入口 / 公开文件，都必须回到整个归属工程做使用面扫描并同步更新调用方。扫描范围至少包括主工程源码、Demo 入口、`import` / `#import`、其它 podspec 的 `dependency`、`Podfile` / `Podfile.deps`、README / 技术文档和脚本中的 Pod 名；不能只通过 `ruby -c`、`pod ipc spec` 或 `pod install` 判断完成。生成物如 `Podfile.lock`、`PodspecDependencyReport` 若本轮未重新生成，最终回复必须说明它们仍可能保留旧引用。
- 修改 Jobs 自建 Pod 的 podspec 或包间依赖，或调整 `Podfile` / `Podfile.deps` 中对该 Pod 的引用时，即使没有改包源码，也必须在同一任务执行[共享依赖变更与 JobsProds 同步](../jobs-objective-c-pods/项目路径与同步映射.md#jobsprods-shared-dependencies)。
- 本地 Pod 修改后，`pod install` 成功只代表 CocoaPods 主流程没有中断，不代表 Pods 工程在 Xcode 里可用。必须继续验证 `Pods/Pods.xcodeproj` 能被 `xcodeproj` 打开、根对象仍是 `PBXProject`、目标 Pod target / scheme 存在、`Development Pods > Pod名` 能展开出 `Core` / `Support` / `Pod` / `Support Files`。如果 Xcode 左侧 Pod 名能看到但没有子项，优先排查 Podfile 脚本或 `JobsPodspecKit.rb` 是否写坏 group / file reference / UUID。
- 建议把本地 Pod 可见性检查写成固定命令：`ruby -rxcodeproj -e 'p = Xcodeproj::Project.open("Pods/Pods.xcodeproj"); puts [p.root_object.isa, p.targets.find { |t| t.name == "Pod名" }&.name].join(" | ")'`，再用 `xcodebuild -workspace 工程.xcworkspace -list | rg "Pod名"` 验证 scheme。只有这两步都正常，才算解决“pod install 不报错但 Xcode 左侧不可展开”的问题。

#### 1.6.1、<span id="podfile-dependencies">`Podfile` / `Podfile.deps` 解耦、展示与脚本边界</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 从零搭建或交付 iOS 原生项目时，先核对[工程蓝本与安装收尾要求](../jobs-software-project/软件项目开发与交付规范.md#ios-native-baseline)，本节继续负责依赖解耦、文件展示及安全调用的具体实施。项目路线未确认时由 [jobs-software-project](../jobs-software-project/SKILL.md)先完成选择询问与可补填文档，不因文档更新触发真实安装或批量改写既有 hook。
- `Podfile.deps` 只维护 `pod` 依赖定义，不直接执行外部脚本；需要挂载脚本时统一放在 `Podfile` 的 `pre_install`、`post_install` 或 `post_integrate` 中处理。
- 依赖清单以直观为先：每个依赖单独写一行 `pod '名称', :path => '实际路径'`；远端依赖直接写名称，版本例外执行 [Pod 依赖版本策略](#pod-version-policy)。可保留 `byJobs` 等分组方法，但不使用 `%w` + `each`、字符串插值或路径推导来压缩声明，方便逐条阅读、注释和调整。
- <span id="podfile-option-alignment">依赖选项列对齐</span>。Jobs 自维护的 `Podfile` 和 `Podfile.deps`（包括 OC 新旧、Swift UIKit、SwiftUI 及 JobsProds）按现有依赖分组排版。同组各行的 `:path =>` 竖向对齐，带 `:testspecs =>` 的行再独立对齐该列。以选项开头的 `:` 为对齐点，在选项前补空格并保留原有缩进。组内条件分支和已注释的依赖行沿用所在组的列位置。纯排版改动保留依赖名、路径、选项及其顺序、注释状态和分组，核对差异并用 `ruby -c` 验证。

  ```ruby
  pod 'JobsBaseUI',     :path => 'JobsByPods/JobsBaseUI@Pods',     :testspecs => ['Stability']
  pod 'JobsNetworking', :path => 'JobsByPods/JobsNetworking@Pods', :testspecs => ['Stability']
  pod 'JobsAppTools',   :path => 'JobsByPods/JobsAppTools@Pods'
  ```

- `Podfile` 里凡是调用外部脚本、`load` 外部 Ruby 文件、`.command`、`.sh`、`.rb` 或 `ScriptsByPods` 下的工具，都必须先判断文件是否存在。脚本不存在、`chmod +x` 失败或脚本执行失败时，默认只打印告警并 `return` / 跳过，不中断 `pod install` 主流程。
- 只有用户明确要求某个脚本是强制门禁时，才允许用 `raise` 阻塞；否则依赖报告、[**CodeGraph**](https://github.com/colbymchenry/codegraph)、资源清理、[**Flutter**](https://flutter.dev/)/[**Unity**](https://unity.com/) 辅助脚本都按“可选增强，失败不阻塞”处理。
- 新增脚本入口时优先封装统一 helper，例如 `jobs_run_external_script(...)` 或 `run_xxx_script`，不要在 Podfile 里散落裸 `system(script_path)`。
- <u>[**Swift**](https://www.swift.org/)</u> / OC 项目采用 `Podfile` + `Podfile.deps` 解耦时，验收必须同时满足：`Podfile.deps` 在 Xcode 的 Pods 工程根组中与 `Podfile` 相邻正常显示，呈现红色 Ruby 钻石图标及文件引用标识，并能打开编辑真实依赖文件。设置 `explicitFileType = text.script.ruby`，不要使用 Xcode 无法识别的 `sourcecode.ruby`；仅添加文件引用，不加入任何 Build Phase。通过 `Podfile` 的安装 hook 自动维护，重复 `pod install` 后仍保持红钻引用态且无重复引用。必须在 Xcode 实际查看图标与引用态，不能只以文件存在、Ruby 语法通过或安装成功代替验收。
- 上述展示挂载及其它 `Pods.xcodeproj` 展示增强都必须先查重，通过 `xcodeproj` API 生成唯一 UUID，禁止手写固定 UUID 或复用已有对象 UUID；只修改必要引用，不加入无关报告等文件。保存后立刻重新打开工程，确认 `p.root_object.isa == "PBXProject"`、根 UUID 未变且文件引用唯一。失败时恢复修改前工程、告警并跳过展示，不阻断依赖安装。历史上不安全的引用写入曾覆盖 `PBXProject` 根 UUID，表现为 `pod install` 正常但 Xcode 左侧 Pods 无法展开；可见性与工程完整性必须一起验收。
- 需要把 `Podfile.deps` 挂进 Xcode Pods 根组时，优先直接复制下面已验证的 hook；不要重新推导 `lastKnownFileType` 或改用手写 PBX UUID。`dependency_path` 固定按 `Pods/Pods.xcodeproj` 相对于 `Podfile.deps` 所在目录设置；已有 `post_install` 时合并到同一个块，保留项目原有逻辑与 Build Settings。本 hook 只添加根组文件引用，不修改 target Build Settings。

  ```ruby
  require 'fileutils'
  require 'securerandom'

  post_install do |installer|
    project_path = installer.pods_project.path
    backup_path = "#{project_path}.repair-backup-#{SecureRandom.hex(8)}"

    begin
      FileUtils.cp(project_path, backup_path) if File.file?(project_path)
      project = installer.pods_project
      root_uuid = project.root_object.uuid
      dependency_path = '../Podfile.deps'
      dependency_refs = project.main_group.files.select do |file|
        file.path == dependency_path
      end
      raise 'Podfile.deps 根组中存在重复引用' if dependency_refs.length > 1

      file_ref = dependency_refs.first
      file_ref ||= project.main_group.new_file(dependency_path)
      file_ref.explicit_file_type = 'text.script.ruby'
      project.save

      reopened = Xcodeproj::Project.open(project_path)
      dependency_refs = reopened.main_group.files.select do |file|
        file.path == dependency_path
      end
      dependency_ref_found = dependency_refs.length == 1 &&
        dependency_refs.first.explicit_file_type == 'text.script.ruby'
      build_phase_refs = reopened.targets.flat_map(&:build_phases).flat_map do |phase|
        phase.respond_to?(:files_references) ? phase.files_references : []
      end
      dependency_ref_in_build_phase = build_phase_refs.any? do |file|
        file.path == dependency_path && file.explicit_file_type == 'text.script.ruby'
      end
      unless reopened.root_object.isa == 'PBXProject' &&
          reopened.root_object.uuid == root_uuid &&
          dependency_ref_found &&
          !dependency_ref_in_build_phase
        raise 'Podfile.deps 引用写入后核验失败'
      end
    rescue StandardError => error
      begin
        FileUtils.cp(backup_path, project_path) if File.file?(backup_path)
      rescue StandardError => restore_error
        warn "[Podfile.deps] Pods 工程恢复失败：#{restore_error.message}"
      end
      warn "[Podfile.deps] Xcode 展示引用维护失败，已跳过：#{error.message}"
    ensure
      FileUtils.rm_f(backup_path)
    end
  end
  ```

#### 1.6.2、<span id="ios-script-readme-sync">iOS 安装与构建挂载脚本的 README 强制同步</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- 凡新增或修改挂载到 `pod install` 或 `pod update` 的外援脚本，或 Xcode 编译 / 编译后的挂载脚本，必须在同一任务更新受影响项目根目录的 `README.md`。触发范围包括脚本本体、调用参数、环境变量、开关、执行条件、顺序和挂载配置；不能只改脚本或只更新脚本目录的说明。移除挂载时同步删除或修正文档中的自动执行声明。
- 固定栏目：Swift 项目写入“项目配置支持”，OC 新、老项目写入“特色一览”，优先合并现有“安装与构建自动挂载脚本”小节。记录当前完整行为，不堆叠变更日志。
- 每项记录脚本入口与相对路径、实际挂载位置、触发时机、执行行为、产物及覆盖规则、日志位置、依赖与迁移要求、执行 / 跳过条件、同步或异步方式，以及失败是否阻断安装或构建；不存在的能力不得推断补写。
- 对照 `Podfile`、podspec 的 `script_phase`、`project.pbxproj` 的 Build Phases、共享 Scheme 的 Pre-actions / Post-actions 与脚本实现核实，只检查实际受影响入口。区分安装前置、`post_install`、`post_integrate`、目标构建阶段和整个 Scheme 构建后动作；不能把最后一个 Build Phase 写成“整个项目编译成功后的回调”，也不能把仅存放在目录内的脚本写成已挂载。
- 共用脚本或跨仓挂载变化必须逐一核对受影响的 Swift、OC 新、OC 老工程，并同步各自 README；保留实际挂载差异，不为文档一致而新增未授权挂载。文档同步不扩大第三方源码修改权限。
- 交付前完成脚本行为与 README 对账、相对链接存在性及 `git diff --check` 检查，说明更新了哪些 README、做了何种验证。未执行 `pod install` 或构建时如实注明；不得仅为验证文档触发安装、构建或外援脚本副作用。

#### 1.6.3、<span id="ios-pod-entry-pairing">Pod Install 与 Pod Update 四类入口联动</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- **触发与方向**。改动任一命令、入口或共用子任务的调用、输入、输出、日志、进度、退出码时，同时检查 `pod install` 和 `pod update` 的下列四类入口。沿真实调用链修复所有受影响的副本，已有共同实现的只改一处并逐入口验证。保留各项目原有依赖、完整与基础模式、安装专属任务及交互边界，不为对齐展示增加维护操作。
- **工作区与在用分期**。以本机 `~/Documents/GitHub/` 为定位起点，核对 `JobsBaseConfig/JobsBaseConfig@Jobs{OC,Swift,SwiftUI}BaseConfigDemo` 三个工程、`JobsOCBaseConfigDemo@ByPods`、`JobsBaseConfig/JobsBaseConfig@JobsFlutterBaseConfigDemo/ios`、`JobsProds/JobsIM/JobsIM@{1,2}/项目代码/大前端代码/移动端代码/iOS`。路径迁移时从菜单配置和工程目录反查，运行脚本使用相对路径。
  1、**Xcode Behaviors**。核对实际挂载的 `Scripts/ScriptsByPods/【MacOS@Xcode】🫘当前工程Pod Install.command/` 与同级 `Pod Update` 同名包，跟踪 OC 的 `Cocoapods相关脚本`、符号链接或转发脚本直至真实实现。保留空回车基础模式与大写 `YES` 完整模式，交互式 PIF 恢复直接回车放行。
  2、**手动终端**。从各工程 `Podfile` 所在目录直接执行的两个命令都要覆盖。查 `Podfile`、`Scripts/ScriptsByPods/jobs_pod_output.rb/jobs_pod_output.rb` 及实际调用的报告、Unity、Flutter、CodeGraph 和 Skills 脚本，防止绕开外层包装时丢失提示或重复打印结论。
  3、**Sourcetree**。反查 `~/Library/Application Support/SourceTree/actions.plist` 中 `Pod_Install`、`Pod_Update` 各自的 `@终端` 与 `@Sourcetree` 动作及 `$REPO` 传参。按[双位置规则](../jobs-macos-shell/Sourcetree脚本路径与挂载规则.md#dual-locations)平行维护 `~/SourceTree.command/SourceTree@MacOS` 与 `JobsGenesis/JobsCommand@SourceTree/SourceTree@MacOS` 的脚本包、说明和登记模板，逐份 `cmp`。应用内窗口无交互时保留纯文本和真实状态。
  4、**Finder 右键 → iOS 开发辅助工具**。查 `JobsGenesis/OS@Extension/MacOS@Extension/【MacOS】iOS 开发辅助工具` 的 `JobsIOSTools/IOSToolsLauncher/IOSToolsLauncher.swift`（Install 直连终端）及 `Scripts/Tools/` 下的 `【MacOS】DispatchIOSTools.zsh` 和 `【MacOS】⬆️Pod_Update.command` 同名包。核查实际注册的 `/Applications/Jobs自定义右键菜单.app/Contents/Applications/JobsIOSTools.app` 中的资源、签名与注册路径，区分源码、已部署和真实菜单验证。
- **验收**。输入前先显示并刷新唯一明确的提示。同一次运行复用已通过的 Homebrew 检查，清理等独立选择保留。终端成功项（含已安装 Skills）与成功结论绿色，跳过黄色，失败红色，失败优先且保留原退出码。下载等待时同一行旋转竖线，克隆另起一行绿色循环 `.`、`..`、`...`。非交互日志无动画和 ANSI。使用模拟命令和伪终端分别验证成功、部分跳过、失败、取消和重定向，同轮对照[挂载说明](#ios-script-readme-sync)。不为展示测试触发真实安装或更新。

### 1.7、<span id="podspec-kit-template">`JobsPodspecKit.rb` / 样例 `*.podspec` 蒸馏规则</span> <a href="#前言" style="font-size:17px; color:green;"><b>🔼</b></a> <a href="#🔚" style="font-size:17px; color:green;"><b>🔽</b></a>

- `JobsPodspecKit.rb` 不是普通工具脚本，而是本地 Pod 的 podspec 基座。新增 Pod 时优先复制同类 Pod 的 `JobsPodspecKit.rb`，并把模块名改成当前 Pod 对应的 `JobsPodspecKitForPodName`，不要把多个 Pod 的模块名混用。
- `build_support_context` 负责扫描 `Support` 真实磁盘目录，把每一级有效文件夹收集成 `Support` subspec 路径，并跳过隐藏目录、`Pods`、Demo / Example / Test、文档截图、构建产物、`__MACOSX`、`.bundle`、`.xcassets` 等不该成为 subspec 的目录。
- `add_support_subspec(spec, support_context)` 负责把 `Support` 目录镜像成真实 subspec 树：每个子目录设置 `header_mappings_dir`，直接源码进入 `source_files`，直接头文件进入 `private_header_files`，资源进入 `resources`；没有直接命中文件时用 `preserve_paths` 保留目录。
- `add_dynamic_support_dependencies(ss, spec, support_context)` 只用于真实存在的 subspec，负责让该 subspec 自动依赖所有扫描到的 `Support` subspec。新增、删除、移动 `Support` 子目录后，`pod install` 应能动态反映真实目录结构，不要手写一长串易过期的固定路径。
- `build_file_support_context` / `add_file_support_dependencies` 适合更细的文件级 Support 依赖：只收集真正有源码或资源的路径；如果没有收集到子路径，则回退依赖根 `Support`。
- `apply_standard_exclude_files(spec)` 用统一排除清单兜底，至少覆盖 macOS 垃圾文件、Git / SVN、[**CocoaPods**](https://cocoapods.org/)、[**Xcode**](https://developer.apple.com/xcode) 工程、Demo / Example / Test、文档截图、CI、临时缓存、日志、备份和压缩包。
- `apply_standard_xcconfig(spec)` 是默认收口点。标准 `pod_target_xcconfig` 包含 `DEFINES_MODULE`、`HEADER_SEARCH_PATHS`、`CLANG_ALLOW_NON_MODULAR_INCLUDES_IN_FRAMEWORK_MODULES`；标准 `user_target_xcconfig` 指向 `$(PODS_ROOT)/Headers/Public/PodName/**`。确需覆盖时只覆盖最小项，不要无意识扩大或删掉头文件搜索路径。
- 新 Pod 模板先 `require_relative 'JobsPodspecKit'`，再构造 `support_context`，再写基础信息、`spec.source = { :path => '.' }`、入口头文件存在性判断、`spec.header_dir`、`frameworks`、逐行 `dependency`、`add_support_subspec`、根级 `Core` 文件声明、真实 `Resource` 资源声明、标准排除和标准 `xcconfig`；`Core` / `Resource` 的 glob 直接沿用 [1.4](#podspec-core-support) / [1.5](#podspec-resources-dependencies)，不再重复包一层 `spec.subspec 'Core'`。
- 新增资源扩展时，优先同步 `JobsPodspecKit.rb` 的扩展白名单和 podspec 的 `resources` / `resource_bundles`，避免资源被误塞进源码 glob。
- `spec.header_dir = 'PodName'` 要和 Pod 名保持一致。根入口头文件只在真实存在时暴露，避免新建 Pod 初期因为入口头缺失直接 lint 失败。

<a id="🔚" href="#前言" style="font-size:17px; color:green; font-weight:bold;">我是有底线的➤点我回到首页</a>
