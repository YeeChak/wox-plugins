# {
#   "Id": "54cae6ab-6d94-4f97-967f-8a60d40580c9",
#   "Name": "i18n:plugin_name",
#   "Author": "YeeChak",
#   "Version": "3.0.0",
#   "MinWoxVersion": "2.4.5",
#   "Runtime": "PYTHON",
#   "Description": "i18n:plugin_description",
#   "Icon": "svg:<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 48 48\"><rect width=\"48\" height=\"48\" rx=\"11\" fill=\"#2563eb\"/><rect x=\"8\" y=\"9\" width=\"25\" height=\"22\" rx=\"3\" fill=\"none\" stroke=\"#bfdbfe\" stroke-width=\"3\"/><rect x=\"15\" y=\"17\" width=\"25\" height=\"22\" rx=\"3\" fill=\"#eff6ff\"/><path d=\"M20 26h15M30 21l5 5-5 5\" stroke=\"#2563eb\" stroke-width=\"2.5\" fill=\"none\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>",
#   "TriggerKeywords": ["ww"],
#   "SupportedOS": ["Windows"],
#   "Features": [{"Name": "ignoreAutoScore"}],
#   "Commands": [
#     { "Command": "back", "Aliases": [":back", "返回"], "Description": "i18n:cmd_back" },
#     {
#       "Command": "next",
#       "Aliases": [":next", "下一个"],
#       "Description": "i18n:cmd_next",
#       "QueryHint": { "Elements": [{ "Id": "app", "Kind": "argument", "Placeholder": "i18n:hint_app", "Required": false }] }
#     },
#     {
#       "Command": "prev",
#       "Aliases": [":prev", "上一个"],
#       "Description": "i18n:cmd_prev",
#       "QueryHint": { "Elements": [{ "Id": "app", "Kind": "argument", "Placeholder": "i18n:hint_app", "Required": false }] }
#     },
#     {
#       "Command": "preview",
#       "Aliases": [":preview", "预览"],
#       "Description": "i18n:cmd_preview",
#       "QueryHint": { "Elements": [{ "Id": "query", "Kind": "argument", "Placeholder": "i18n:hint_query", "Required": false }] }
#     },
#     { "Command": "slots", "Aliases": ["槽位"], "Description": "i18n:cmd_slots" },
#     {
#       "Command": "bind",
#       "Aliases": ["绑定"],
#       "Description": "i18n:cmd_bind",
#       "QueryHint": { "Elements": [{ "Id": "slot", "Kind": "argument", "Placeholder": "i18n:hint_bind", "Required": false }] }
#     },
#     {
#       "Command": "unbind",
#       "Aliases": ["解绑"],
#       "Description": "i18n:cmd_unbind",
#       "QueryHint": { "Elements": [{ "Id": "slot", "Kind": "argument", "Placeholder": "i18n:hint_slot", "Required": false }] }
#     },
#     { "Command": "status", "Aliases": [":status", "状态"], "Description": "i18n:cmd_status" },
#     { "Command": "help", "Aliases": [":help", "帮助"], "Description": "i18n:cmd_help" }
#   ],
#   "SettingDefinitions": [
#     {
#       "Type": "checkbox",
#       "IsPlatformSpecific": false,
#       "Value": { "Key": "fast_switch", "Label": "i18n:set_fast_switch", "DefaultValue": "true", "Tooltip": "i18n:set_fast_switch_tip" }
#     },
#     {
#       "Type": "checkbox",
#       "IsPlatformSpecific": false,
#       "Value": { "Key": "pinyin_search", "Label": "i18n:set_pinyin", "DefaultValue": "true", "Tooltip": "i18n:set_pinyin_tip" }
#     },
#     {
#       "Type": "checkbox",
#       "IsPlatformSpecific": false,
#       "Value": { "Key": "learn_searches", "Label": "i18n:set_learn", "DefaultValue": "true", "Tooltip": "i18n:set_learn_tip" }
#     },
#     {
#       "Type": "checkbox",
#       "IsPlatformSpecific": false,
#       "Value": { "Key": "show_monitor", "Label": "i18n:set_monitor", "DefaultValue": "true", "Tooltip": "i18n:set_monitor_tip" }
#     },
#     {
#       "Type": "checkbox",
#       "IsPlatformSpecific": false,
#       "Value": { "Key": "show_topmost", "Label": "i18n:set_topmost", "DefaultValue": "true", "Tooltip": "i18n:set_topmost_tip" }
#     },
#     {
#       "Type": "textbox",
#       "IsPlatformSpecific": true,
#       "Value": { "Key": "exclude_apps", "Label": "i18n:set_exclude_apps", "DefaultValue": "", "Tooltip": "i18n:set_exclude_apps_tip", "MaxLines": 2, "Style": { "Width": 420 } }
#     },
#     {
#       "Type": "textbox",
#       "IsPlatformSpecific": true,
#       "Value": { "Key": "exclude_titles", "Label": "i18n:set_exclude_titles", "DefaultValue": "", "Tooltip": "i18n:set_exclude_titles_tip", "MaxLines": 2, "Style": { "Width": 420 } }
#     },
#     {
#       "Type": "textbox",
#       "IsPlatformSpecific": false,
#       "Value": { "Key": "custom_aliases", "Label": "i18n:set_aliases", "DefaultValue": "", "Tooltip": "i18n:set_aliases_tip", "MaxLines": 4, "Style": { "Width": 420 } }
#     },
#     {
#       "Type": "textbox",
#       "IsPlatformSpecific": false,
#       "Value": { "Key": "custom_names", "Label": "i18n:set_names", "DefaultValue": "", "Tooltip": "i18n:set_names_tip", "MaxLines": 4, "Style": { "Width": 420 } }
#     },
#     {
#       "Type": "filePath",
#       "IsPlatformSpecific": true,
#       "Value": { "Key": "desktop_dll", "Label": "i18n:set_desktop_dll", "DefaultValue": "", "Tooltip": "i18n:set_desktop_dll_tip", "Extensions": ["dll"], "Style": { "Width": 420 } }
#     }
#   ],
#   "I18n": {
#     "en_US": {
#       "lang_code": "en_US",
#       "plugin_name": "Window Walker",
#       "plugin_description": "Instant window switcher with pinyin search, UWP detection, slots, refinements, in-place window actions, DWM live preview, and optional virtual desktops.",
#       "cmd_back": "Switch to the previous window",
#       "cmd_next": "Switch to the next window of the current or specified app",
#       "cmd_prev": "Switch to the previous window of the current or specified app",
#       "cmd_preview": "Open DWM live preview for matching windows",
#       "cmd_slots": "List quick app slot bindings (@1-@9)",
#       "cmd_bind": "Bind an app to a quick slot (1-9)",
#       "cmd_unbind": "Unbind a quick slot (1-9)",
#       "cmd_status": "Show Window Walker diagnostics",
#       "cmd_help": "Show shortcuts and filter reference",
#       "hint_app": "Optional app name",
#       "hint_query": "Optional window filter",
#       "hint_bind": "Slot (1-9) and app name",
#       "hint_slot": "Slot (1-9)",
#       "set_fast_switch": "Fast focus hand-off",
#       "set_fast_switch_tip": "Return early once Windows confirms the target foreground window is stable.",
#       "set_pinyin": "Pinyin search",
#       "set_pinyin_tip": "Match Chinese window titles by full pinyin or initials.",
#       "set_learn": "Learn search habits",
#       "set_learn_tip": "Remember which app you pick for a search query (stored locally in plugin cache).",
#       "set_monitor": "Show monitor badge",
#       "set_monitor_tip": "Show display name tail tag on multi-monitor setups.",
#       "set_topmost": "Show topmost badge",
#       "set_topmost_tip": "Highlight always-on-top windows with a warning tail tag.",
#       "set_exclude_apps": "Exclude apps",
#       "set_exclude_apps_tip": "Comma or newline separated exe patterns (e.g. Widgets.exe, *overlay*).",
#       "set_exclude_titles": "Exclude window titles",
#       "set_exclude_titles_tip": "Comma or newline separated title wildcard patterns.",
#       "set_aliases": "Custom app aliases",
#       "set_aliases_tip": "One per line: exe=alias1 alias2 (e.g. msedge=browser docs).",
#       "set_names": "Custom app names",
#       "set_names_tip": "One per line: exe=Display Name (e.g. code=VS Code).",
#       "set_desktop_dll": "VirtualDesktopAccessor DLL",
#       "set_desktop_dll_tip": "Optional path to VirtualDesktopAccessor.dll for cross-desktop switching.",
#       "tool_list_windows": "List open Windows application windows with HWND, PID, title, exe, and state.",
#       "tool_activate_window": "Activate and focus an open window by HWND.",
#       "tool_manage_window": "Minimize, maximize, restore, or toggle always-on-top for a window by HWND.",
#       "tool_close_window": "Request graceful close (WM_CLOSE) for a window by HWND."
#     },
#     "zh_CN": {
#       "lang_code": "zh_CN",
#       "plugin_name": "Window Walker",
#       "plugin_description": "极速窗口切换：拼音搜索、UWP 识别、快捷槽位、原生筛选器、就地窗口操作、DWM 实时预览及跨虚拟桌面。",
#       "cmd_back": "切换到上一个活动窗口",
#       "cmd_next": "切换到当前或指定应用的下一个窗口",
#       "cmd_prev": "切换到当前或指定应用的上一个窗口",
#       "cmd_preview": "以 DWM 实时窗口预览匹配结果",
#       "cmd_slots": "查看快捷槽位绑定 (@1-@9)",
#       "cmd_bind": "绑定应用到快捷槽位 (1-9)",
#       "cmd_unbind": "解除快捷槽位绑定 (1-9)",
#       "cmd_status": "查看运行状态与诊断信息",
#       "cmd_help": "查看命令与过滤语法说明",
#       "hint_app": "可选应用名称",
#       "hint_query": "可选窗口筛选词",
#       "hint_bind": "槽位 (1-9) 及应用名",
#       "hint_slot": "槽位 (1-9)",
#       "set_fast_switch": "极速焦点切换",
#       "set_fast_switch_tip": "在 Windows 确认前台焦点稳定后立即完成切换，减少等待延迟。",
#       "set_pinyin": "中文拼音搜索",
#       "set_pinyin_tip": "支持全拼和首字母匹配中文窗口标题。",
#       "set_learn": "记忆搜索偏好",
#       "set_learn_tip": "根据历史选择提升常用应用排名（仅保存在插件本地缓存）。",
#       "set_monitor": "显示屏幕标签",
#       "set_monitor_tip": "多屏环境下在行尾显示所在显示器。",
#       "set_topmost": "显示置顶标签",
#       "set_topmost_tip": "为置顶窗口显示高亮标签。",
#       "set_exclude_apps": "排除应用",
#       "set_exclude_apps_tip": "按逗号或换行分隔进程名通配符（例如 Widgets.exe, *overlay*）。",
#       "set_exclude_titles": "排除窗口标题",
#       "set_exclude_titles_tip": "按逗号或换行分隔窗口标题通配符。",
#       "set_aliases": "自定义应用别名",
#       "set_aliases_tip": "每行一条：exe=别名1 别名2（例如 msedge=browser 浏览器）。",
#       "set_names": "自定义应用显示名",
#       "set_names_tip": "每行一条：exe=显示名称（例如 code=VS Code）。",
#       "set_desktop_dll": "虚拟桌面桥接 DLL",
#       "set_desktop_dll_tip": "可选填写 VirtualDesktopAccessor.dll 绝对路径以支持跨虚拟桌面切换。",
#       "tool_list_windows": "列出当前打开的 Windows 窗口及其 HWND、PID、标题、进程与状态。",
#       "tool_activate_window": "按 HWND 激活并聚焦指定窗口。",
#       "tool_manage_window": "按 HWND 对窗口执行最小化、最大化、还原或切换置顶。",
#       "tool_close_window": "按 HWND 向窗口发送关闭请求（WM_CLOSE）。"
#     }
#   }
# }
"""Local Wox 2.4.5+ window switcher; Windows only, no extra dependencies.
Start-page MRU is intentionally omitted because window HWNDs and PIDs are ephemeral OS handles."""
from __future__ import annotations

import ntpath
import os
import re
import sys
import threading
import time
from collections import OrderedDict
from functools import lru_cache

from wox_plugin import (
    Plugin,
    QueryResponse,
    QueryRefinement,
    QueryRefinementOption,
    QueryRefinementType,
    Result,
    ResultAction,
    ResultTail,
    ResultTailType,
    ResultTailTextCategory,
    UpdatableResult,
    RemoveResultOption,
    RefreshQueryParam,
    CopyParams,
    CopyType,
    WoxImage,
    WoxImageType,
    LogLevel,
    ShowToastMsgOption,
    SetSettingOption,
    PluginToolAnnotations,
    PluginToolDescriptor,
    PluginToolError,
    RegisterPluginToolOption,
    InvokePluginToolHandlerResult,
)

def _svg(body):
    return WoxImage.new_svg(
        '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" '
        'fill="none" stroke="var(--wox-theme-icon-color)" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round">' + body + '</svg>'
    )

ICON_SWITCH = _svg('<path d="M13 2 4.5 13.5h5.5L9 22l10-13h-6z"/>')
ICON_CLOSE = _svg('<path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/>')
ICON_COPY = _svg('<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/>')
ICON_FOLDER = _svg('<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>')
ICON_PREVIEW = _svg('<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="12" cy="12" r="2.5"/>')
ICON_MINIMIZE = _svg('<path d="M5 18h14"/>')
ICON_MAXIMIZE = _svg('<rect x="5" y="5" width="14" height="14" rx="2"/>')
ICON_RESTORE = _svg('<rect x="4" y="8" width="11" height="11" rx="2"/><path d="M9 8V6a2 2 0 0 1 2-2h7a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2h-2"/>')
ICON_PIN = _svg('<path d="M12 17v5M9 4h6l-1 6 3 3v2H7v-2l3-3z"/>')
ICON_EDIT = _svg('<path d="M13.5 6.5l4 4M4 20h4l10.5-10.5a2.83 2.83 0 1 0-4-4L4 16v4z"/>')
ICON_SEARCH = _svg('<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>')
WINDOW_ICON = WoxImage.new_svg(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48">'
    '<rect width="48" height="48" rx="11" fill="#2563eb"/>'
    '<rect x="8" y="9" width="25" height="22" rx="3" fill="none" stroke="#bfdbfe" stroke-width="3"/>'
    '<rect x="15" y="17" width="25" height="22" rx="3" fill="#eff6ff"/>'
    '<path d="M20 26h15M30 21l5 5-5 5" stroke="#2563eb" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    '</svg>'
)

# Win32 entry points are published only after a complete tier is bound.
_win32_lock = threading.RLock()
_win32_core_ready = _win32_actions_ready = _win32_preview_ready = _win32_hook_ready = False
_win32_local = threading.local()
C = W = u = k = d = HWND = None
DWORD = BOOL = CB = MonitorInfo = ThumbProperties = EVENT_CB = None
enum_windows = enum_child_windows = visible = is_window = iconic = zoomed = None
monitor_from_window = get_metrics = get_monitor_info = title_len = title_get = class_get = None
owner_get = long_get = thread_get = foreground = ancestor = shell_window = None
open_process = process_image = close_handle = dwm_attr = show_async = set_foreground = None
post_message = bring_top = attach = peek = current_thread = set_pos = None
create_window = destroy_window = get_client_rect = translate_msg = dispatch_msg = get_module = None
register_thumb = unregister_thumb = thumb_size = update_thumb = set_event_hook = unhook_event = None
get_message = post_thread_message = None


def bind(dll, name, result, *args):
    f = getattr(dll, name)
    f.restype = result
    f.argtypes = args
    return f


def _bind_missing(dll, name, result, *args, target):
    if globals()[target] is None:
        globals()[target] = bind(dll, name, result, *args)


def _load_ctypes():
    global C, W
    if C is None or W is None:
        with _win32_lock:
            import ctypes
            from ctypes import wintypes

            if C is None:
                C = ctypes
            if W is None:
                W = wintypes


def _ensure_win32_core():
    global _win32_core_ready
    if _win32_core_ready:
        return
    with _win32_lock:
        if _win32_core_ready:
            return
        global u, k, d, HWND, DWORD, BOOL, CB, MonitorInfo
        _load_ctypes()
        if u is None:
            u = C.WinDLL('user32', use_last_error=True)
        if k is None:
            k = C.WinDLL('kernel32', use_last_error=True)
        if d is None:
            d = C.WinDLL('dwmapi', use_last_error=True)
        if HWND is None:
            HWND = W.HWND
        if DWORD is None:
            DWORD = W.DWORD
        if BOOL is None:
            BOOL = W.BOOL
        if CB is None:
            CB = C.WINFUNCTYPE(BOOL, HWND, W.LPARAM)
        if MonitorInfo is None:
            class MonitorInfo(C.Structure):
                _fields_ = [('cbSize', DWORD), ('rcMonitor', W.RECT),
                            ('rcWork', W.RECT), ('dwFlags', DWORD), ('szDevice', W.WCHAR * 32)]
        _bind_missing(u, 'EnumWindows', BOOL, CB, W.LPARAM, target='enum_windows')
        _bind_missing(u, 'EnumChildWindows', BOOL, HWND, CB, W.LPARAM, target='enum_child_windows')
        _bind_missing(u, 'IsWindowVisible', BOOL, HWND, target='visible')
        _bind_missing(u, 'IsWindow', BOOL, HWND, target='is_window')
        _bind_missing(u, 'IsIconic', BOOL, HWND, target='iconic')
        _bind_missing(u, 'IsZoomed', BOOL, HWND, target='zoomed')
        _bind_missing(u, 'MonitorFromWindow', W.HANDLE, HWND, DWORD, target='monitor_from_window')
        _bind_missing(u, 'GetSystemMetrics', C.c_int, C.c_int, target='get_metrics')
        _bind_missing(u, 'GetMonitorInfoW', BOOL, W.HANDLE, C.POINTER(MonitorInfo), target='get_monitor_info')
        _bind_missing(u, 'GetWindowTextLengthW', C.c_int, HWND, target='title_len')
        _bind_missing(u, 'GetWindowTextW', C.c_int, HWND, W.LPWSTR, C.c_int, target='title_get')
        _bind_missing(u, 'GetClassNameW', C.c_int, HWND, W.LPWSTR, C.c_int, target='class_get')
        _bind_missing(u, 'GetWindow', HWND, HWND, W.UINT, target='owner_get')
        _bind_missing(u, 'GetWindowLongPtrW' if C.sizeof(C.c_void_p) == 8 else 'GetWindowLongW', C.c_ssize_t, HWND, C.c_int, target='long_get')
        _bind_missing(u, 'GetWindowThreadProcessId', DWORD, HWND, C.POINTER(DWORD), target='thread_get')
        _bind_missing(u, 'GetForegroundWindow', HWND, target='foreground')
        _bind_missing(u, 'GetAncestor', HWND, HWND, W.UINT, target='ancestor')
        _bind_missing(u, 'GetShellWindow', HWND, target='shell_window')
        _bind_missing(k, 'OpenProcess', W.HANDLE, DWORD, BOOL, DWORD, target='open_process')
        _bind_missing(k, 'QueryFullProcessImageNameW', BOOL, W.HANDLE, DWORD, W.LPWSTR, C.POINTER(DWORD), target='process_image')
        _bind_missing(k, 'CloseHandle', BOOL, W.HANDLE, target='close_handle')
        _bind_missing(d, 'DwmGetWindowAttribute', C.c_long, HWND, DWORD, C.c_void_p, DWORD, target='dwm_attr')
        _win32_core_ready = True


def _ensure_win32_actions():
    global _win32_actions_ready
    if _win32_actions_ready:
        return
    with _win32_lock:
        if _win32_actions_ready:
            return
        _ensure_win32_core()
        _bind_missing(u, 'ShowWindowAsync', BOOL, HWND, C.c_int, target='show_async')
        _bind_missing(u, 'SetForegroundWindow', BOOL, HWND, target='set_foreground')
        _bind_missing(u, 'PostMessageW', BOOL, HWND, W.UINT, W.WPARAM, W.LPARAM, target='post_message')
        _bind_missing(u, 'BringWindowToTop', BOOL, HWND, target='bring_top')
        _bind_missing(u, 'AttachThreadInput', BOOL, DWORD, DWORD, BOOL, target='attach')
        _bind_missing(u, 'PeekMessageW', BOOL, C.POINTER(W.MSG), HWND, W.UINT, W.UINT, W.UINT, target='peek')
        _bind_missing(k, 'GetCurrentThreadId', DWORD, target='current_thread')
        _bind_missing(u, 'SetWindowPos', BOOL, HWND, HWND, C.c_int, C.c_int, C.c_int, C.c_int, W.UINT, target='set_pos')
        _win32_actions_ready = True


def _bind_message_dispatch():
    _bind_missing(u, 'TranslateMessage', BOOL, C.POINTER(W.MSG), target='translate_msg')
    _bind_missing(u, 'DispatchMessageW', W.LPARAM, C.POINTER(W.MSG), target='dispatch_msg')


def _ensure_win32_preview():
    global _win32_preview_ready
    if _win32_preview_ready:
        return
    with _win32_lock:
        if _win32_preview_ready:
            return
        global ThumbProperties
        _ensure_win32_actions()
        if ThumbProperties is None:
            class ThumbProperties(C.Structure):
                _fields_ = [('flags', DWORD), ('destination', W.RECT), ('source', W.RECT),
                            ('opacity', W.BYTE), ('visible', BOOL), ('client_only', BOOL)]
        _bind_missing(u, 'CreateWindowExW', HWND, DWORD, W.LPCWSTR, W.LPCWSTR, DWORD, C.c_int, C.c_int, C.c_int, C.c_int, HWND, W.HMENU, W.HINSTANCE, C.c_void_p, target='create_window')
        _bind_missing(u, 'DestroyWindow', BOOL, HWND, target='destroy_window')
        _bind_missing(u, 'GetClientRect', BOOL, HWND, C.POINTER(W.RECT), target='get_client_rect')
        _bind_message_dispatch()
        _bind_missing(k, 'GetModuleHandleW', W.HMODULE, W.LPCWSTR, target='get_module')
        _bind_missing(d, 'DwmRegisterThumbnail', C.c_long, HWND, HWND, C.POINTER(W.HANDLE), target='register_thumb')
        _bind_missing(d, 'DwmUnregisterThumbnail', C.c_long, W.HANDLE, target='unregister_thumb')
        _bind_missing(d, 'DwmQueryThumbnailSourceSize', C.c_long, W.HANDLE, C.POINTER(W.SIZE), target='thumb_size')
        _bind_missing(d, 'DwmUpdateThumbnailProperties', C.c_long, W.HANDLE, C.POINTER(ThumbProperties), target='update_thumb')
        _win32_preview_ready = True


def _ensure_win32_hook():
    global _win32_hook_ready
    if _win32_hook_ready:
        return
    with _win32_lock:
        if _win32_hook_ready:
            return
        global EVENT_CB
        _ensure_win32_actions()
        if EVENT_CB is None:
            EVENT_CB = C.WINFUNCTYPE(None, W.HANDLE, DWORD, HWND, W.LONG, W.LONG, DWORD, DWORD)
        _bind_missing(u, 'SetWinEventHook', W.HANDLE, DWORD, DWORD, W.HMODULE, EVENT_CB, DWORD, DWORD, DWORD, target='set_event_hook')
        _bind_missing(u, 'UnhookWinEvent', BOOL, W.HANDLE, target='unhook_event')
        _bind_missing(u, 'GetMessageW', BOOL, C.POINTER(W.MSG), HWND, W.UINT, W.UINT, target='get_message')
        _bind_message_dispatch()
        _bind_missing(u, 'PostThreadMessageW', BOOL, DWORD, W.UINT, W.WPARAM, W.LPARAM, target='post_thread_message')
        _win32_hook_ready = True


class Window:
    __slots__ = ('hwnd', 'pid', 'title', 'exe', 'cls', 'minimized', 'order', 'path',
                 'maximized', 'monitor', 'topmost', 'desktop', 'other_desktop')

    def __init__(self, hwnd, pid, title, exe, cls, minimized, order, path='',
                 maximized=False, monitor='', topmost=False, desktop=-1, other_desktop=False):
        assign = object.__setattr__
        assign(self, 'hwnd', hwnd)
        assign(self, 'pid', pid)
        assign(self, 'title', title)
        assign(self, 'exe', exe)
        assign(self, 'cls', cls)
        assign(self, 'minimized', minimized)
        assign(self, 'order', order)
        assign(self, 'path', path)
        assign(self, 'maximized', maximized)
        assign(self, 'monitor', monitor)
        assign(self, 'topmost', topmost)
        assign(self, 'desktop', desktop)
        assign(self, 'other_desktop', other_desktop)

    def __setattr__(self, name, value):
        raise AttributeError("can't set attribute")

    def __delattr__(self, name):
        raise AttributeError("can't set attribute")

    def _values(self):
        return (self.hwnd, self.pid, self.title, self.exe, self.cls, self.minimized,
                self.order, self.path, self.maximized, self.monitor, self.topmost,
                self.desktop, self.other_desktop)

    def __eq__(self, other):
        if other.__class__ is self.__class__:
            return self._values() == other._values()
        return NotImplemented

    def __hash__(self):
        return hash(self._values())

    def __repr__(self):
        fields = ', '.join(f'{key}={value!r}' for key, value in zip(Window.__slots__, self._values()))
        return f'{type(self).__qualname__}({fields})'

    def __reduce__(self):
        return type(self), self._values()

    def _with_state(self, minimized, maximized, topmost):
        if (minimized, maximized, topmost) == (self.minimized, self.maximized, self.topmost):
            return self
        return Window(self.hwnd, self.pid, self.title, self.exe, self.cls, minimized,
                      self.order, self.path, maximized, self.monitor, topmost,
                      self.desktop, self.other_desktop)


ALIASES = {
    'msedge': 'edge microsoft browser 浏览器 微软',
    'chrome': 'chrome google browser 谷歌 浏览器',
    'explorer': 'explorer file 文件 资源管理器',
    'code': 'vscode visual studio code 编辑器',
    'windowsterminal': 'terminal wt powershell cmd 终端',
    'obsidian': 'ob obsidian 黑曜石',
    'wechat': 'wechat wx 微信',
    'weixin': 'wechat wx 微信',
    'ms-teams': 'teams',
    'notepad': 'notepad 记事本',
    'systemsettings': 'settings 设置 偏好',
    'applicationframehost': 'uwp',
}

APP_NAMES = {
    'msedge': 'Microsoft Edge', 'chrome': 'Google Chrome', 'firefox': 'Firefox',
    'brave': 'Brave', 'explorer': '文件资源管理器', 'code': 'Visual Studio Code',
    'windowsterminal': 'Windows Terminal', 'obsidian': 'Obsidian',
    'wechat': '微信', 'weixin': '微信', 'ms-teams': 'Microsoft Teams',
    'notepad': '记事本', 'pwsh': 'PowerShell', 'powershell': 'Windows PowerShell',
    'winword': 'Microsoft Word', 'excel': 'Microsoft Excel', 'powerpnt': 'Microsoft PowerPoint',
    'wox': 'Wox', 'pixpin': 'PixPin', 'clash verge': 'Clash Verge',
    'clash-verge': 'Clash Verge', 'chatgpt': 'ChatGPT', 'qq': 'QQ',
    'spotify': 'Spotify', 'siyuan': '思源笔记', 'ticktick': '滴答清单',
    'systemsettings': 'Windows 设置', 'calculatorapp': '计算器',
}

_LEGACY_FOLDER = os.path.join(os.environ.get('LOCALAPPDATA') or os.path.expanduser('~'), 'WoxWindowWalker')
LEGACY_CONFIG_PATH = os.path.join(_LEGACY_FOLDER, 'config.json')
LEGACY_HISTORY_PATH = os.path.join(_LEGACY_FOLDER, 'history.json')
LEGACY_SLOTS_PATH = os.path.join(_LEGACY_FOLDER, 'slots.json')
WINDOW_CACHE_TTL = 0.18
PROCESS_CACHE_TTL = 12.0
FOREGROUND_INTERVAL = 0.35

I18N = {
    'en_US': {
        'lang_code': 'en_US',
        'state_minimized': 'Minimized',
        'state_maximized': 'Maximized',
        'state_topmost': 'Topmost',
        'desktop_label': 'Desktop {n}',
        'slot_tag': '@{n}',
        'ref_view': 'View',
        'ref_state': 'State',
        'ref_monitor': 'Monitor',
        'ref_desktop': 'Desktop',
        'view_windows': 'All Windows',
        'view_apps': 'Group by App',
        'state_all': 'All',
        'state_normal': 'Normal',
        'state_min': 'Minimized',
        'state_max': 'Maximized',
        'state_top': 'Topmost',
        'mon_all': 'All Monitors',
        'desk_all': 'All Desktops',
        'desk_current': 'Current Desktop',
        'desk_other': 'Other Desktops',
        'act_switch': 'Switch to Window',
        'act_preview': 'Live Preview (Window)',
        'act_pin': 'Always on Top',
        'act_unpin': 'Unpin Topmost',
        'act_min': 'Minimize',
        'act_restore': 'Restore',
        'act_max': 'Maximize',
        'act_copy_title': 'Copy Window Title',
        'act_open_folder': 'Open App Folder',
        'act_close': 'Close Window',
        'grouped_sub': '{n} matching windows · {title}',
        'empty_title': 'No matching windows',
        'empty_sub': 'Try an app name, window title, pinyin, or ww help',
        'toast_copied_title': 'Copied · {title}',
        'toast_pinned': 'Pinned on top · {title}',
        'toast_unpinned': 'Unpinned · {title}',
        'toast_minimized': 'Minimized · {title}',
        'toast_maximized': 'Maximized · {title}',
        'toast_restored': 'Restored · {title}',
        'toast_closed': 'Closed · {title}',
        'toast_slot_bound': 'Bound @{slot} to {app}',
        'toast_slot_unbound': 'Unbound @{slot}',
        'toast_slot_save_err': 'Failed to save slot binding.',
        'toast_switch_err': 'Window switch failed. Check Wox logs.',
        'toast_close_err': 'Failed to close window.',
        'toast_op_err': 'Window action failed.',
        'toast_preview_busy': 'Switching preview window...',
        'toast_history_cleared': 'Learned search preferences cleared.',
        'err_no_desktop_bridge': 'Cross-virtual-desktop switching is disabled (configure DLL in settings).',
        'err_desktop_switch': 'Could not switch to target virtual desktop.',
        'err_window_gone': 'Window was closed or invalidated.',
        'err_focus_denied': 'Windows did not allow the target window to take focus.',
        'err_close_failed': 'Could not send close request to window.',
        'err_no_nav': 'No target window to switch to',
        'err_no_nav_sub': 'Open at least two matching windows first.',
        'err_no_preview': 'No previewable windows',
        'slot_empty_app': 'No open window for this app',
        'slot_empty_tip': 'Type ww bind {slot} <app> first',
        'slot_none_title': 'No quick slots bound',
        'slot_none_sub': 'Example: ww bind 1 edge',
        'slot_unbound': '@{slot} is not bound',
        'slot_unbind_title': 'Unbind @{slot} · {app}',
        'slot_unbind_sub': 'Press Enter to confirm (does not close windows)',
        'slot_unbind_act': 'Unbind',
        'slot_bind_title': 'Bind @{slot} · {app}',
        'slot_bind_override': ' · replaces {app}',
        'slot_bind_act': 'Save Slot Binding',
        'slot_no_apps': 'No running apps to bind',
        'slot_no_apps_sub': 'Open an app window first, then search its name',
        'slot_switch_act': 'Switch to Window',
        'preview_row_sub': '{label} · Enter for Live Preview',
        'preview_row_act': 'Live Preview',
        'clear_hist_title': 'Clear learned search preferences',
        'clear_hist_sub': 'Press Enter to confirm (keeps slots and settings)',
        'clear_hist_act': 'Confirm Clear',
        'status_ver': 'Window Walker 3.0.0',
        'status_counts': '{w} visible windows · {s} quick slots',
        'status_desktop': 'Virtual Desktop',
        'status_desktop_on': 'Enabled',
        'status_desktop_off': 'Disabled (optional DLL in settings)',
        'status_hist': 'Search Preferences',
        'status_hist_val': '{n} learned queries (cache)',
        'status_uwp': 'Modern UWP Resolution',
        'status_uwp_on': 'Active',
        'help_1_t': 'ww [search]',
        'help_1_s': 'Enter switch · Ctrl+Enter live preview · Ctrl+T pin · Ctrl+M min/restore · Ctrl+L copy · Ctrl+Q close',
        'help_2_t': 'ww back / next / prev',
        'help_2_s': 'Switch to previous window or cycle windows of current/named app',
        'help_3_t': 'ww preview / :apps / :min / :max / :top',
        'help_3_s': 'Use the top Refinements bar (Ctrl+Shift+V/S/M/G) or legacy :flags',
        'help_4_t': 'ww bind 1 edge / @1 / slots / unbind 1',
        'help_4_s': 'Quick app slot bindings',
        'help_5_t': 'ww status / :clear-history',
        'help_5_s': 'Diagnostics and clear learned search history',
    },
    'zh_CN': {
        'lang_code': 'zh_CN',
        'state_minimized': '已最小化',
        'state_maximized': '已最大化',
        'state_topmost': '已置顶',
        'desktop_label': '桌面 {n}',
        'slot_tag': '@{n}',
        'ref_view': '视图',
        'ref_state': '状态',
        'ref_monitor': '屏幕',
        'ref_desktop': '桌面',
        'view_windows': '全部窗口',
        'view_apps': '按应用分组',
        'state_all': '全部状态',
        'state_normal': '正常窗口',
        'state_min': '已最小化',
        'state_max': '已最大化',
        'state_top': '已置顶',
        'mon_all': '全部屏幕',
        'desk_all': '全部桌面',
        'desk_current': '当前桌面',
        'desk_other': '其他桌面',
        'act_switch': '切换到窗口',
        'act_preview': '实时预览（独立窗口）',
        'act_pin': '窗口置顶',
        'act_unpin': '取消置顶',
        'act_min': '最小化',
        'act_restore': '还原窗口',
        'act_max': '最大化',
        'act_copy_title': '复制窗口标题',
        'act_open_folder': '打开程序所在目录',
        'act_close': '关闭窗口',
        'grouped_sub': '{n} 个匹配窗口 · {title}',
        'empty_title': '没有匹配的窗口',
        'empty_sub': '试试应用名称、窗口标题、拼音，或输入 ww help',
        'toast_copied_title': '已复制 · {title}',
        'toast_pinned': '已置顶 · {title}',
        'toast_unpinned': '已取消置顶 · {title}',
        'toast_minimized': '已最小化 · {title}',
        'toast_maximized': '已最大化 · {title}',
        'toast_restored': '已还原 · {title}',
        'toast_closed': '已关闭 · {title}',
        'toast_slot_bound': '槽位 @{slot} 已绑定 {app}',
        'toast_slot_unbound': '槽位 @{slot} 已解除绑定',
        'toast_slot_save_err': '保存槽位失败，原绑定保持不变。',
        'toast_switch_err': '窗口切换失败，请检查 Wox 日志。',
        'toast_close_err': '关闭窗口失败，请检查 Wox 日志。',
        'toast_op_err': '窗口操作失败。',
        'toast_preview_busy': '正在切换预览窗口...',
        'toast_history_cleared': '搜索偏好已清除。',
        'err_no_desktop_bridge': '跨虚拟桌面功能未启用，请在插件设置中配置 DLL。',
        'err_desktop_switch': '无法切换到目标虚拟桌面，请检查 DLL 兼容性。',
        'err_window_gone': '窗口已关闭或失效，请重新搜索。',
        'err_focus_denied': 'Windows 未允许目标窗口获得前台焦点。',
        'err_close_failed': '无法向窗口发送关闭请求。',
        'err_no_nav': '没有可切换的窗口',
        'err_no_nav_sub': '先打开至少两个相关窗口',
        'err_no_preview': '没有可预览的窗口',
        'slot_empty_app': '应用当前没有打开的窗口',
        'slot_empty_tip': '先输入 ww bind {slot} 应用名',
        'slot_none_title': '还没有绑定槽位',
        'slot_none_sub': '例如 ww bind 1 edge',
        'slot_unbound': '@{slot} 尚未绑定',
        'slot_unbind_title': '解除 @{slot} · {app}',
        'slot_unbind_sub': '按 Enter 确认，不会关闭窗口',
        'slot_unbind_act': '解除绑定',
        'slot_bind_title': '绑定 @{slot} · {app}',
        'slot_bind_override': ' · 覆盖 {app}',
        'slot_bind_act': '保存应用绑定',
        'slot_no_apps': '没有可绑定的应用',
        'slot_no_apps_sub': '请先打开应用，再搜索名称',
        'slot_switch_act': '切换到窗口',
        'preview_row_sub': '{label} · Enter 实时预览',
        'preview_row_act': '实时预览',
        'clear_hist_title': '清除搜索偏好',
        'clear_hist_sub': '按 Enter 确认；不会影响槽位及设置',
        'clear_hist_act': '确认清除',
        'status_ver': 'Window Walker 3.0.0',
        'status_counts': '可见窗口 {w} · 槽位 {s}',
        'status_desktop': '虚拟桌面',
        'status_desktop_on': '已启用',
        'status_desktop_off': '未启用（可在设置中指定 DLL）',
        'status_hist': '搜索偏好',
        'status_hist_val': '{n} 条记录（本地缓存）',
        'status_uwp': '现代 UWP 应用识别',
        'status_uwp_on': '已启用',
        'help_1_t': 'ww [搜索词]',
        'help_1_s': 'Enter 切换 · Ctrl+Enter 实时预览 · Ctrl+T 置顶 · Ctrl+M 最小化/还原 · Ctrl+L 复制标题 · Ctrl+Q 关闭',
        'help_2_t': 'ww back / next / prev',
        'help_2_s': '返回上一个窗口 / 同应用循环；next edge 可指定应用',
        'help_3_t': 'ww preview / :apps / :min / :max / :top',
        'help_3_s': '推荐使用上方筛选栏 (Ctrl+Shift+V/S/M/G)，亦兼容传统冒号语法',
        'help_4_t': 'ww bind 1 edge / @1 / slots / unbind 1',
        'help_4_s': '快捷槽位绑定与切换',
        'help_5_t': 'ww status / :clear-history',
        'help_5_s': '查看运行诊断、清除搜索偏好',
    },
}


@lru_cache(maxsize=2048)
def normalize(value):
    if value.isascii():
        return value.lower()
    import unicodedata

    return unicodedata.normalize('NFKC', value).casefold()


# Embedded character readings derived from ICU 76.1 Han-Latin / Latin-ASCII.
# ICU copyright: Copyright © 1991-2024 Unicode, Inc. All rights reserved.
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of the Unicode data files and any associated documentation (the "Data Files")
# or Unicode software and any associated documentation (the "Software") to deal
# in the Data Files or Software without restriction, including without limitation
# the rights to use, copy, modify, merge, publish, distribute, and/or sell copies
# of the Data Files or Software, and to permit persons to whom the Data Files
# or Software are furnished to do so, provided that either (a) this copyright
# and permission notice appear with all copies of the Data Files or Software,
# or (b) this copyright and permission notice appear in associated documentation.
# THE DATA FILES AND SOFTWARE ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
# EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
# MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT OF THIRD
# PARTY RIGHTS. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR HOLDERS INCLUDED IN
# THIS NOTICE BE LIABLE FOR ANY CLAIM, OR ANY SPECIAL INDIRECT OR CONSEQUENTIAL
# DAMAGES, OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS,
# WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING
# OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THE DATA FILES OR SOFTWARE.
# Except as contained in this notice, the name of a copyright holder shall not be
# used in advertising or otherwise to promote the sale, use or other dealings in
# these Data Files or Software without prior written authorization of the copyright holder.
_PINYIN_DATA = (
    'c-mZDiIU<v68u(Q*a9EWSOIp-$1lpG<hK#iJu`iPE$gVt%FH^_zdo(wzeltEd!>Kxsrmiqo0@;WfBgIWK2Ch){rgw_-aY+m^S>ki'
    'Thj0AW0U@M)0X+^obvB$uQdF7mY3tlE9HM}d7ESS*KNPQ`|{~ses3uM`+d9o$ebGe@7Vmm<M(R#)pz;dnAhLC=YQky`^N8g%Gb`R'
    'yx8xW?!Py^4fv_wFLe_?|31yB+(+KZr+;mO`|8X64GCYmm)D<vFOYv1{d<ky`=|0}{oUCo;|<Hl{(FUG(D%*>-}?>Ezuzm|ntyZo'
    '&iZ?S-)lX~b^WexE8qKFjc=5n@d9hPf#vsZciem#nQtniTdu!J_%fbD{*7S%4OqrV-pf_tcAIj!<x30SX8HZnTyFVH|Nefzn+J^D'
    't^82)`=#Hj{+{9Q7JkpI%jE_J3?S}g{C%N(A1_db>nNi!l$%<b@*5|v+|P6PE5lp9{`mdkQU0}-Yj|nA_;BClMTZq1znlFgJ+$)q'
    'cOU!jmOc&UUU}-}YvoQF3@@G=-gC(u8{YNr)6S=*$>^^h<!*jcWy9Pl@73d0%A@|>ba~W&zw0O;m@0hhquh_a{JU2yg|j@9--FbI'
    '{>>Mzf%3&N#V{NH@HorFyKPt<bJjfVFef=qyMOnFhq>}onMatj`^Hz|b138go7cZP=*y!_yu9B)Y#5EQ0`!mHmw%(O=(=y5=39B('
    'qaSH`<=+DQY<wWiiWzhKehMoD7g>H8qwxFE@7Bu;c{TkW(sRI*?aM>ye>eBRs`&l};h}5z4WbuFxxrg`#F=B4F#5kQ?)5dxb192('
    ';*{y|*NVX_Psi&uR<<@A-f|gUT=X}uxCpP^lXK(Wn#;(I`QMt#pE3d3GT@mbc}`eBWvqX1{oB6=&e1X|Pt3TtmNhq|GW&iXWl{AQ'
    '&|J2>SJ}qOBi+htluPJ!6`Au6k6_1-l<8Z3x;*W7xhss{jXyhX<w89LRxbSV@<;jqCk7z>2K#p(8=giPxZexSzyE5V82E;5Qy$)L'
    'H_^sW_N|uxDQgI$URL<4jPPC_D3)5s`=0PrM~+Up+J`rVG7Y^Pe^-(l?5x--%Lazchxh;GmW_4rZ~6V}w?mXihJF6`1n~mp(T$rQ'
    '#({0B!{cnq=wsHG8N;h9PvT!Ua2tJa4{Z`hZQZmUf0M7g);(>pyW;oC7-RL8J>mDFckZJ5<vvrHFDuvN_8YE-Up&f6{ax0-0Y}m|'
    '>z*GOGd-_*irj$C%<C&7QZ8Y_`Q&9-rgnL7@5~LL{Maq?h$s*Bz>ZmNzs%^ec(CBG2y~bxY~sH+E5BPF2Ink)`o;xy&%B3cqwlqN'
    'y5(5<y*bwVZ%LJ}54ykdBW1tl+A8m&>5{QUl%-kTvYeCUJ-MZAoN+i@%PZ}iq8!<>8TG$k-OEms%jIWHt7mzCYy*1gukx$d?e2Wj'
    '0VhSLO?L1;^qX;b%sA8dFAnRPFt>1`|2DX}EU@zZdC(KUtUIyD`OvT;IuFl@GiJbBl(X@LDaHLZrV-w$jQwAZ4YlLr#p(6oSn@FV'
    'UBS*TJ^gF9xb5F14%m;%V}0Yr%L*$y2WDx*X<3G}{M3{g_H5ilFb~QL9-B7uFQbkQbE#z{g7I0n&2yU`u-wW$_t;klE{xxc?D{Bg'
    'c>d-UUU$INmxF-Mp`7b)&A>M!krEb_m-^ed1*|;w?^p;+*`~a6@@Zq6K~z&Vat<h_26y$0<-xlyYhlw}?+#ONGBuu=4fcn#NqqGY'
    'LywnP%P5waS`Lw{g?N_n+c2zU$(Mg|O_Y($oC0T#BPK^2(P>gl5&L3#9DHJBTxX5llN+gmjI!_fF25QC&L_@Byfe3L567l`t86=G'
    'M#NF}h&b=P*)lYD1gYclj{R%OJ~($pJa@kC@74yL>|YN2zro)tKh0;j>deHCy!E#pXbA!b1w9Qf_o>|k`*+!kcsP_zaov1z2Tn|l'
    '=C@oLHgCLbd0cUkWt30uE_jw$YrkQOYy!s*mV3DhjO<e0{-d+=m2`M2L@3W@z!~z$P2FO#8=gAT$|+ys5R9o7dzs8TUby_W7CLX{'
    'kIyS(pvw-N`BG)h?M_e1n<6Ox9eN)wiWAcePn@sEIe?RUQ{bxS+y7qqG2pL-hmh{)_iE*fzrV`u|Gxa@VQ?ri;4ouYN_J2l^@3p?'
    '_=QMoIJ^H8ZLfm@0p(YSa7WGuOh9BzjgIQw7s}1N<+zvWgq41B&p4EllncXlqVN!7$Vpx<?XQd+_RWUZI^x2(J?RV|FeiTRc=<id'
    'H~jpD6B*<5i#)Is9XL7%?5Qym4@4$!WHz2Q$`iGVAy|4K&0Kjp59L?dSg~ayj*5<T<CqnEk+M%~njHgAo+l&TvT*u%#${5zaANqp'
    'E4%7aj!zu^BQoZdJJh{qHkh0}LknNgsKtp}?zjZ!<lSpwm|HgejCo$t9&S(kz?%7%uOnb@*7`AUV9K;-0DM#CRhG;x^S=mNZals`'
    'sU94pe|`LbHoy&MNQ2u{Fml(%Fe$b!TXYE-m|>LZp@c>^bQ_2xa4J2#xt55ryxfPGT<@v*`y~V{NL$Ms8@MAR<Ot(spTF@=UrKJU'
    '9WNXt&ypwhqyYz5`FJwM!;iK&%KbRYOdXLk_<Z5v`HL6J1Ng08h8e#f!>W7p=zj2ZOH|%5{eColWF?m1R4CK4>^KAGZ1?+j$?G3w'
    'pQ=fc-<FF;KR4rLN&xuWw3)qPuAG|MWxQIvWqIdU^5N7+&WMDX=f}iE#w)%2211JuLSzCB@!heUMz|-v<pqw}GtbL8F*w9q;xv6Q'
    '#@X<KJRz~tkVZ4$n{}E!6CQ0DIsHb8Jl7EjM^j72v0v;;<*8$wN&+(jmB15fz4w)K?;~I(@hE%@SVN2*eXy5Es65OU;)#uEWY&vg'
    '1(w-^n<=NE)5K51$fu-BkL=*Lyc6O?&5?o&Y~?8|2zPKKj*6Bd=zB2QyAygtx?IxLWl%s<PN?!M79JKjn9H9>6M22f@CRi_Bd&HS'
    'laJ3u$kQu1Iso4Asv(WwqFbYj*tOMibq*LqWbWBdz68TKT{Y&L#!diVtKDAb>1Xh!GB!+1%MWzg>iM0gcCo$u>QJI7uG`<l#N!0Q'
    'q<<s*X%NP(y1!fF3<zN{@AKh<ZPX*07z@8L?iEROnGN*^Zb;P2v5G~VnYQ=(VTOu~w!F?VhVEMeN+1Au@Ps`X{k(|tm9bO)gWQtw'
    's{*3(CanU4FTgF_U>W<5!t6711sNMF&tw%6%7tEbDf~n66LQJSJmk@o2M1ghQ9@avAHJA3$r3&_5tp5UCJ%u%Zzcr4yBP>GmWg@K'
    'njl{SN9CIYlm<@Zl07s|O3KR&#{U3d65TCJ7k^eDEx=?Ng0R4n04ZVRmzhX}2D|xyoD?s3mYq0ncz%a6rsFcf`9|eQl^wTtG<z4~'
    'r5y;Dpi>z!sjrV=8(#4D{n6p~--dJOMZjdh;r!)3l?5Pl|M$@lDLJ^SBh~`6#o6Z&450Hbu=^!Ye|Zyds|kSlv}HcuFDG<4@ZJpF'
    '@UXUWIQ~{>8I?_u(uh=g_Nmuv!#<~E#HQ?2jS32bLV1Q^$3}?%xs`aS{NNjzoVF*P#P`H(XX3_&S+O+Q!^VNx1Ttd)VddBY(vh{{'
    'AOxBa)0Md6tMUN$S%hi7SfpgC0wR^Vbd#dMJu|c_Q=sK;_cG@DTkphz3lv%+6VAPzx5^{|C+y_8e-NJfWNwyggQNSK2#u5gy=-db'
    'z40sM6a|KhYnsdE^}FK|D3+(aAS@c{&)sxT3YSRQ34ZTV?t&GJ@{1gd){}Y!6uzo*@+t4~_A-19+-KL{+wv*@33kAOQUT)Riou-_'
    '%t6?9B9s*<`g?4@$FmZrB#^8u|4lfOPpZd0S|STXgTNk3R8az!ConnO2)5m_$Ns~DXK4gy->n=lyrNGDHp(SD8o(;Q2R28ciAXCz'
    'Ml3EY0%TT$k}yt^a+&4)Jric%k_5nEX5wwefy>CS;nZ+{FW4wH&t2f`Kh4%JVid+uGh>4WLnas!pdqsbTyA+j1$;mjbZ8Y8V2_iz'
    'VMRrWM_Gf0FL4=bihbYlcaJ>{J3KO@5^WsYKc2PaqHuI>T4=xf+YEsqd|7eK{09CZkdavpLz1!smyu)2(z2d43(vbD1c@@vs6~Ra'
    'Sx|X-UL(PjNvIDXHV#q=zqE>pMB-#)K>-giBZw$PI4+zXdrX<FW!aYFZP5bhxy>RDBLssyenS?+i0aL~^mnr#)kw;=&YBi>OP*o5'
    'soD9Qw2sR3EjPvSKQgmsptYP=sQ4gX!ydVoh;OJh$xS#^pEy=!Gird{@u}}Dzm&y^+-|~5e-TPW^2Ag8z|?ICgLRmXE~nsGm5r?y'
    '&RC#rN+xj*gsRH6{%r8G??GqKiZq2Vt5C34gz}|Wm3YpLoF8}9e99!+OFV$(+B1S+b%SsT!+w?)%Qcj37P}$dW8iuN2=pm|3JaHI'
    'Q$1P7+8E7F3=o-KphCibVD0IYc%a<r_r^2HN?^<KSd$iOAR=$y0dkN-!&^4UP6s+pJG|VI7~~)TEmQsh<h#7gU1;GWYqFIQDc3#?'
    'ni*L$=sj?3-r2js0D!GjoH66D(>#z=>EZ^!WpD0%zngq&M~}+Uh}nQ^Xf_7-pN2*E#1r`U>UiBZlRpf^BwW0VIrf7U(N4J<Uh1y+'
    '`S$`^PKce#Q(QJ&Px;t2QxqBqHbIU@2$zq)BOv*&(fNREqYT;D2$#gLmFHUK;O6LP&?@{QqUcejUQjGo5cT{0UEoYR7}<X}x|}8X'
    'r5o%Me+^4UPv<`0<V|14H>ObbDaP?*6=>rm;la*T(PPtN#6AGpy(!WuH*z)sadcc6WydIUc<>mJ4DjOH%nH+bmNyt#Jef6=r&ivj'
    'Jh{0dggRXjxC=fjyV<(w6}~{F%C+%GdOL)}k<bW32h>nDk>B+_Rp0rI>$D&U>bc}sjOsJ7ipsgL61+n6yEiy)|A@IN5W^`iocGQg'
    'xqNp|@mLFH_nRGv)Ro<^!n!8%EKqZDv<1YczyVVuC{~%Z<MvtMz{1TEtLMo=HMiJujmt)OtUPV}qVQ}+LaJ@dWny`&L!E2$ma|=U'
    'O#DFCI1><>%?KlJyvE-~2F(38orOo74Z#S#$QmgG2@HPt<>-53nE7j}wc&fK0hXN!rpxs?kXV+e%6#K=P(dCs%ZQuTw{{jM2#aS1'
    'kFVd~f5}Mzz67AO{LS<b(GDIEX6eBlov}s<kyU|t@f9|P!ygBzFBS~=oBq86fq?(ug$50VPVo3tE`mRu0?c@3)dY|zmcXjK-EV6v'
    '$MT1XIynHnC@~^Y_=q;p&Pw&vH~{NZAHu_03^uVKHzn~8R))zdV)+u=|7|+bfjE>JW%<}~LavM=%U<*#>`WxEPcD`!s*C@t(ljI6'
    '`>+gfma%zmxPYC|1jq%u0I+i3V<WCoFND7!4Lg@I=LrjN+~t|PEhTIb2tP2>LkK3|R0U~aY#A6ORvkY92rfCvvmu)G4P^UHVgnKg'
    '<5gqB$zJw|J}Yv%xg38qn-EAQ-sOlq8kGZX4K5OMr%x=tmUxR%7NR-Pcu4f%-6DtwXvqf-lp7V3a@6T^zsZxb6_orN1`)a@?$fyS'
    '^1u=DHsYGxh;`|lzpIekC&G)33*Frmi0B=xHKW+bLHS)ER}~W)vkQs8ofQ#i&(d@bNb}7Zjx|S&TorVn`I{@%Jz+AQ&kd``<xp!~'
    'vj*y!H}l^PvV?d}BKv(a0$hQA0|L<OTa!`aBv6x)*1$7&#M+)?piBWOzuG8QLa5ekERg9;$1c+fS1SX-$PxSTMifz1z@BK-9iRsH'
    'y11*2*TOS-z}z|nO5PLJEmwL^4j?gt3-gdTEz_Ll!V}O6n}>SJH0CJ~I>(G@OiAMwrDRq2xM?Q-PKtLn<z{af&+%t=h1_L!@sei8'
    'yKSSe=X9wNsmaH69?Tz60~+B{hjyYpraIBrAx_x2Zhm-r?GTkzY_(f<wH7Iuuq@tuNuOs#_6Y^^R#kMA{@&U>Sa^Q`e();oxE&{g'
    'kDH>=GVr~5tBY7=3_H%CaqveO-HSJ-(Ej8gaKW*<)0Fdqo9re;tqkl!7F_u#0bOsz#hcLXD%iq3n0Je>HYA&<rqa|)7q@A^5%EOk'
    '*4GOBG1M?@S4|dWm_~)Pzo`F`6c;HE54yf#n*W!znV<^58JIOltKy0#U3Tg})w+}F-`(VcOvP?dXv<_Q^}4t5%F%zl&2wFtwVYG-'
    'w-9e&UE}aZ6(S3?T$tPIf7)cmETFa4V(|#Uans&bq7ocJrL>nfQL3Cs8HiG1_GvB^=y#4Mcnsbk6ONCOZ~}@bOWkia&cq&B^Um`('
    '>0nCUJ4T)yqiPF#!!T(V?$KiJe6U`JH!pj-P#ql&zd;^UE10r2^|GV5j`Siw`R0lgNt`u=Dx@IpY2`;B#2yf8s1`QjvQ7sfU)OYR'
    'gK*XI$lIVp620TT^LwENp_BL|V<p;FN)U=FVjs5RCSwmr!3?m$s;ts+46uS#=z<dlW>5D-^yrVQwohZ=?2MxBf`gl!Sh0`~)S44^'
    'Fjsa}0DsgS{1B0+TszYFn>MH;4}SeM@zJd$>y;a86EipAMVM1JW#Ov-^oS2up@+hI5C-Ai57x>8^DilxHq95d12R^BPZx>#7bIKm'
    '+$Df2@!gV{hZ2Jo@Axm^6>_sy6`P5GdKXNjMe>-!upz42qU7~v)qZR)=NBg*ORgIswOV#P1VOSSQ2r2a9fHkN0-rMP4^uEoWb;H_'
    '$Dm+&^tf+xOoO^w?#?LAB%<t$-}>FLNUfM=&j{6wWAdbADU!1V*vi0M;GskgpLWs#mEMlXsE$G*1WdXPg3I4Nk0z1%96me~nWSH`'
    'R8(T+UyTxUrs{xh<`fLASN72qMW8Jxv<jiiND)=SOLvBE??6I2GsizZS_QjfD=V*E*3xIg9=|uM7@~xU_NX_S-0)vIYo99DBDkTg'
    '(te_Kd5fhtGjy93#Yypi0+L@zV0HNr^U~wG6T#5hEQBwx!w44bWC0!74D3HqYI@T(Ux`WaXA@^+ij_@N4$;@)C}|nI_hC$(^eZxB'
    'VRLbYdWs&Z06Z~`#QtZF(_1{y4>qcT@=V$)2LzR05-^#!kaGJJW*C424`OCRiMRLUF1#?idE_X_BkV>DcleV3q8@fAZ+w@q+&k(H'
    'y0C%URbjG$9K|CHoDse9xYUqEVf+yP4o@`dpUhiwRBca|%GQB(gN1d2$%C>+IcjMjzZtV&%nc)ZlAhx${|0Zv(AWfCdSdj205J;~'
    'C_`F?>5uqaKsv+#hf0F_YV(@RCb{wHwxayJbGihPMweF(XfGCminH7~0D&zH+4h|QxQ<v_TI2byjpJ2C{;u$EIDGJ>g`94{tJ9z*'
    'xZ-e`lhWKdh=C%F8cO8l%=IR@uQx&hU*y6OBhzabf)aXMV6O7<*c6@oZtF~_y1rR!Y<ZffJ|w!`n{a}Xs1b)gL`fkMo2*zWFS7y^'
    'kUZ>VYB>=&yx&Uk1TGcu!{+e=RF*VYbM~&g#yZ+LK@c;NoN%ZFPQ-|ZO2cye;i~E(jOFC!fnn)u*s)n?hOMvnrh6ojS$Gl?_{L*<'
    'sLJ4S_@q5(H^YXc(5hs3SugP=gH;inMN+OoVgr~|Am$BwGedp;kwvim?EoE9L9hn0+2X5z65;QpbPxynO;lUaAC=R+1a=%;C2LY5'
    'wkFrUnR-969|Q0&lHKoF>@HxqA7SY6I(SI9osS6d4_9_(g05?foW}YEX4EFeFZE5CP{W%LNly$5Unx)PxjBK)mdFjHTUEXfzlT6c'
    '#3ktPK<0@8!N35cRFd&$Y)peCND+`zL-2WQf~@?X4XvDzA2ISqs~@$=9oX~zz4~cv0tKrDE-;)_S(Tz?l(y_GQUbI**cm9H84~v!'
    'lIl9fNkATR4GUhGtVGmX`*fM%Pn|Dh#R(}`C4u@fzFGjdl%VBF1s`IL_mp*h3OD%b?J3v+wJ3|vDY%`#0?=_Ms`RE%)oj~;gNlGk'
    'Xh~7{qYxy*i-S2Ow{=FonR>AUSRVkW4{v`^qRyEABOawid#@xG4(NYl)K<ax<HT#pNI0!&xa;RGQ0h~BO_1s=+oYJT;a<M8Vj=|9'
    'nIhhF!hBxHpx=Ws-1*tye43OKmKQBy%5G%gP#Qe}&@HtI2w<^lSX3%xmp>!{I4peJEnNH+LSQt!m@LV+0I*Ly2s!v{K7}F{ZP@sK'
    '8S8`3y;T74%7WT%gW{AqN#JQEN^e?8fMMgHL}PTtiBz1~pc46*A-dDi)=l;Ej$v26gP$!(K;lAu00ROrk<C3DEmFkCAdYySeV49^'
    '#KYj1KSLBgd3+mCMBaU(bS#=F7d2w-gqTWmfOtlLBd=6dh(b_6+YvTFEapK1?xFpB3ItM8l7Miy+bf01JoIJ~PR(h<4r!TRSy6Z@'
    '57s8Ba4QRc=iZ48!2(pGSia>)!%+951DOCFH;@WLbb|gId=B`^U3ssiU}sHYXBM5EUX)4Q0V?5SnYXNv_O#>&gmo@O27R51zrBd+'
    'UzJ3)$1pd>&ed*?$t&gOv;@6w=|C-w9-euv6y{hQN9=e!>&jYPSsFeDCfbAbIx29WdWk*abV)7MH8NXl2e~$jsDI)pFnF&BU>~dN'
    'n<xx$==e~O{}FT6RFJ~La}BPKWD!xBxsTd`j?m^y)EP0<MTG_Jnv~BQHWUg+^JZGODB74V&rG#;gW3N|R-n8S)!WI^n-DIql`q{k'
    '{5NGFXTzW$4hOx1Wo8O%8UoaMHpZeQX(F!NL@9;rqbJff@a0;QB}}3NfeKG-*%ZxKLBT8g%X)Jt-xy5<aLxY``urw|@0z5f(kE?o'
    'Z=mNvlGNIarx&)85j2w$O8g^CB~*OjkAF513h^c?8tREWn+kP<SAhiGOoda?ud>HQVyuyxhVtJgF7h4-z>P(KDT_8CGP0!C3~XOX'
    'GCAs=2G=@p>&PRfEcv13OvZ)QfUDXFZIM!qI{z77ZdsB`Ay>~NqHyI5W<_-`z7CdtpVz9#!0FI744l4*aXx{BKeC7#tcdnhjxyE7'
    '5k`gQzS&UX7Ih?T>^o-yPxYS4@-OpdvCmC+R#4eWu-b{_&oD3jQ^Z=6`rR8Tks}^7H2fgPr?Vvk!J|^h15F^&ZemWss}n=G)$7<y'
    'L!{|PCg11q{wNjraiP=f#x42w;(`+g4skX%lh$cEt5w%+S9^lvGYtuAWqY!YOht}8o=d6>i&b3Daq}d4xCX%}6Z9HzEv491*^Oxb'
    '0mA89fq40+j^=T*)JwdUTcrf=nFaB?8J4VsdLi6V8p87IlUPmbKXaDW>;#se|Dp))V_ftPdLn~;y*S))a&jo26gL^9X^l%;$hopu'
    'GEl2)2@hpb-z0V-Yt)fEFD&6%uEp46%&KcK8Q7ino#IW2@KOJiL(C_nP;D`4E8iZY*YP<?YF1L=XVg}o^{x+x%^kMrO#I2zy3?S*'
    'NBldM>!R-TX*ATJb$wz>>k(*TYE70(vf#$u)-PAVtGhyz&Qx+}@G(ow1rFLoRq%J=tS~ppaWrewnscZsrP#0)<$s1`sl=vuRJVbl'
    '*};lA<NC^D?S}}KB`OZ!to&p7Z(!6il%mCfYhUw#w2S(`u)MiQ09Bschw^7+rUgJH^9cQ@vVjog=I~@s((=`UPv^CChgZp$<8W}~'
    'Ico1vD;`osoZx<nM>`On+yA4#nX(m0r82~XO!>ShSJ+Tp0&9qdy>%^{MZT7vXM-77xl5vP1oFnv*W$QD`7DyBCzv36GM);_l>|nL'
    '1A6I2k_lRXz_|jx$#ttWv3^OPiq=V+AggY>VnCx<F5C#RSlQCuZ{is&n<*lIb_PQz$r^WZPjrN49b*HpeHS@Xkp>8un@&^}a;zc8'
    '*)Zjr_js$&wpsOIxW8GIfiv+YOdVJ=RwrS)zAB$LE7ZWpY_Q>A=t|YTC)l8UZm;ACD2-Oh*_Qtb_6`=P$jJ(v7YUN=5=i<fqady9'
    'h9|MpbxR2uIe&m&1<X(3bnvQ7q7rdag+fqCEQl$d>S3uY=!7d$#F7$!vw3hIYMN<wH1I9U4iKIl3nlc5lrC!Vp3Vi27|xl&>H|N;'
    'T2pe+){Dw?hP3w6L_q^t&dePhjLSi0Hkd5s&q}4+Xhx<Ms0pQM4F=^v_P;a43&o^lIx%wnfIBTC--**ZMhRPw)(WF?a)otAM=lh-'
    'oj4HPz-^_B<H^x*1S>O%uffJq6h!%pU_;_}C&|{egD!FH4--O4{4j9CT1YcNqMk|KW-7Ld`v;eTP3)lAUJ;Swp}Le6<in;3{G%5$'
    ')OQ7$iS1K7-q_1%5Z@q9*-mr<gfA^g;D<T-dA0io!?8Em5)6krtkaii7E@3p@Jc9fjY8N}3r&=+E?Ml-^j`&CCXTZY&emiNqMFF!'
    '#|$!+tTZOcv#~dA0Z*`~Ion0#15v+H9aS(y;d!O7Ib%En(-l!OUM>m=tLSW&)rFR9zZ3<a2Ys3c(}Kwz<oYudzrjAU1Xc6RL>Ag6'
    'Ae7KLA`d1JB`5CMX={^7KnR(6Wzv*?J+tp|3m+~dyhN^cD5B#gNB1=DQi!-$g9N=c?&#yi(R<JVuw+cBhu~&R+h&vA6r1OJaH)Xm'
    'xtY~Dc-sMcAT&sp2cfw}WFP<C6CPd&<x+yDlWGNzWpki8I+=gussz?qi|Q@ie{?z_xLF24X}Ch%VI^DLlbBwbLwcSoYjwLr|FJRS'
    'P$}iei1<^Tg31ADAV&g1)-6T_hOeN%+fA{KwJ55;g)k)h9^o!|iH}TfhzhUqVt#3XO?O)&&0+^Po_QU~)k!Ee{}5x@!`E<@H2a<9'
    '(j|)A7Il?FVFptl2zV`n#ive{GgwSQ7~X>D`zN|-0a{=zl${Cmff>T$uoe#B)&$Bi5}glJ8P!JdZ{W;Yz={*zza|E5RJ?DBB*@-D'
    'fP!hlZ#+}5#|OMLz2@YrpqU%mY{ZIp2}z0S-AT*_5)ml#!Rk^`b{?SvCY`155Q;kPq3i`;yh(ovmRDi9*|%WMe#SC<Y?)7SmwFCj'
    '%e1H@?Sh=eqi^h0htqq716Q9^roccfo4B_0i==;>f)6qP2@N$a#ZpzVWJct3Q!ji)o&?vEhJl~#rwX#)@)?#7jvsQpXR}(tobb`3'
    '=6uh>C>$;z3N#MR;wT2`C8iU8oavVHrV?4<l&az6n-LhSf>4c<X;;UP@+l65qGy6g9qnwi(Nz9Bla-;MIP2zoe^h1$Qu`)pa1xjb'
    '(I&N}MLZ^}lsoq}@c_z3u{S}Wl&4c<9`~dWltG!654^ZC#G!z&b^({7wHKxeiFf5euR?I2;Tm!z7az#vAwimcD;8z)c)80bV&6nC'
    'XS%LONtc4Q(ZX%0@uQO*i-?Do3bVjsa*(N?Bq@O!w#?J6&=cBlI3gKSC(}n{Bl(zc92Zg`C=Q@kQUj;DM$|FT3VozgFK}lav=A}Z'
    'hV%JPMMIF7IM7{nr+fp{lHJE>DdU?NU&Ap7oQOOw1XVAXd0}}F+iOIfJqGf#JZYIIjNoQbE+6~J3>P=+_Xk_FAw_xE(d<yMhUznE'
    'VoB;RF(7mxtUic3yZBXriu;HpCybUb#%;3V*n5ggBBaQ<=t{$CZO0$raEd=0@?yW)tRm$OWF4xMWyI|3(6miWg>J->Aye#|wN}U>'
    'B#g0B`$7^wLdWVMOrfi+al0w_9Tut_k$4@vD$;gS;4`fw2MYNGmW-^g%cb$c(0rL~^vZ*s)pDcy{97cRmKIHap&2Mo?u`hGBm)7>'
    'Yo=6JZV|7PU1VKJ&wZPezo2xExxGr@EIVArFHfC-fGaRF#r^+~5U3=`=gl69ERNEeYwZayIwI^D7%)9VLdO(ubq;|7BWbFvbP-hC'
    'Qw})GK1wnIyA4qQqL`Ivwo?IH@+tA1>DE*q0}>XRHHI93B-&1R@?uzY%tEKj5O}c3R^^pGHgOgvoyT`69L1;Wn$?oAAY~sh1)9}`'
    'NAUp*jFI>;%ixzK^(?2FQ)S2NeQFP1&5(K%ppcJUgFSRjVYpqZKsgSN0$E-Z>)1Uu;)r<&MQzL76Ddo(X&VWBB@oLT)s~Ct!9bkf'
    ')yTd17gmcOZ5N}n=5Xy(0;hKvSV|=D+e@3>*)H%EJSZ?el8TtNIeNfMxOH4{4B&Iy^o?6XlPoIS2oB6hP4)ACSry(jIZ|)UtQv<1'
    '4j+`O$_bXo&faiaeQ)B^Fx=cp9A$D{!mB1MEY{#3-F1S(WY+vDLGjyFMuXpbxu#Yrh2=c2`3p<@_V&TKm`UAQgsz8P6Uu8+cX~QK'
    'TtW>*Cj91VoEui<B1uzX`c#~cFbdjnBm|>9^IG%rg_)|>_ShI(LIGN0QfIphv(pjr={H+4E`lArHLXWefk9EDf3`Ovc*WzhdMqRo'
    '<Yc`okD}N4yh-v-A2<u64*TveiFLY0*?d#|s<}7bnDEWXkbCeL?Q^FHE^m=kwn-Fp)ea%{g0!5r5!?$E7+CxT98g0mSZ>zJ>^Iv|'
    '&1NS~E=GivyyCcxA!%=VtQcyyd`(7QRXDNA%r<YX2v!S?SGpMe!)P>%%X*7>IoaP~lE3*D%<55hOXzGSy+bB*H@!x!mEA?bg{PK5'
    'his24g&`V1mM5OZQO?QKhd1q}KhnT6q~40Wx|eMRmU}~&t=*EGFWe1g8v0KH#(Lq|b`6(ERx+HA9bFgM908-0w^}RPu5(aII!KYl'
    '{hPNwHKDWhKrB`W+y*o5d16qD&RF|q6&#k#T^Rl8;`=uk>UhbgvPBWtGQsafm5^l%%c?0WStEpLlc_B6(tw8;&aj_BkcQ9oCQ4;t'
    ')X5POU0d`<)1;f~WLp<GY3?MGyepJAxe8EKGw;dv7G-PCvMJHSyDK*j8Yr$S&>B94Hp^=VLC(icCxQm>g*^l#bmQ2tFW&8;HnGO@'
    'O+Lr$UKubgr)qfZ*bPM^*i;%aMI#uGaj*ej6F2tFBFZHal|&+teGcCqPsinB=)HVG(f>#0B+ne4_M5CmHw$02Vy7lN9vUyAl6##x'
    'dnTd5f>qa=5hXFHrNAW*X}%~VwA7!X66~xe9Kn-gX_u$<%w%YfXrBC512~ft{16qrV-svI+x$Pi;9q#EkD?@CEF@#nRPEDXez4AN'
    'Oq;(TaVfZwBnp!-EQ?RUMWT=%QbQlCBQkF8M1vC(u#rJY=e#}>S^wsXF9l_YPZj5XbMP;+wj0kUmdoKmjMOWe|DL_}LzZ&p<V_~#'
    ';BI2roxpi=&G8c}P%p3vV%@08?M=5_7+#)JQ_bsf!T`Oa{MX0|d2{j>r7tDPHj0R8CItA9*~m+K|H!%-lS-*)ZxUYXyhT-n^=!Pc'
    '^)8XLhx6S*n3X({Oxr13_ZVB&9k7EJuky_$&VWU<qPMCpQ*){1K@YV_t$KL=lYNuHbfW<_g^zCX!+*S$Fq*i^n3a@}J0V=^nm>)U'
    '-CGl-Ca4Qs1G0hFSE&Q81QO(IRpdFDJ7&5A_nbyklws{gQid{tfS$G>wA=!&u7+k0Gt(RKA5;zxfkpWk<tQM!9v1#vd72u19O8qt'
    'iVx<7#OhT?zYP{TQ+Ao2E?YLo;ZHJ@#g3?NTikp_Tfo*)rljy{jNux5rrr=TeWO^nEGI~r65$-U(#sGD{>qeuk)S-cD0|}9(Za$b'
    'LLj$d(sl)`GPPNo5P({?*4Rw0O&3?bxyFf%A<Z|F)`H`4QUNRP92Z<!aejk}hjK(K;t1XFnxr*FRct3YIg5#*#6Rh-{`-Scja<+l'
    's&R?7J4m@mWz5KlYkMsVn4~Hc)0=Pxv*J%^?*E`RvO(^lEbx&9--hANyYZ*UGtmnw=;VwV%K>L?pIok`mHIR0F54P6qH4k;IqF3i'
    '=`1ULlx7DZu#c=$=^5ELB%^je|0)qcc&xf49J#Z^COM4EbLAf{gGi)v81|l~dGHwCxr8x(B3Mn7qPf1(qDcN9H1<>RKyQbf2s0za'
    'cSK5M<9Tlu^nb*NkaM8bacrrwTYa?JqEGSlEjlo8?zV|7Y;LSto3J$p%~ZbC{OOlM(Ah3auaF5d<LW@-73$N|wC~wy++daH%DqTq'
    'HcmA-O6@tGL?6~JW1OJ9d~RcFROQZAOC;@Uj=rlUyI2A*P23y&U1q_l=a#)at5kd&R;$;!6@EkmoO84WIcxzY0>L1P_k5uraxWv3'
    '_MUZMIfp${W%Kpv(zt=7l*xwZBgrzops-%a3=O?pL5ZB^CJ9M3CqLB2$yq;;s*l9uz0kNTr6gIY8C1khtJ!MgBma|o=4Yc?xRo~`'
    'NSQ$YiP=yr-wvysMw3!B@Y}=wVb^WY*PQ1^7e!U_aR+mOC29APd~Z&0<gn{K_L-!ZP<Op!P-aczM!905n?dr=JR0`<lZ@H4et6jr'
    'SI_XL<^8H87}7p+c*)$e%dU#N22;9D5yi{0U$htfk>#c0GfI6?e{9WoKV&4ZaH&UIw0rP(MrAlG83PaiMt&I2`g6{SI3#o9lPh($'
    ';xznt*t3Zz-QGy1LHo`ThI%Y8J*CPX2hI=bCm2T2HgyYYDdlA*f;D^u-)us_R@tjIupGl#hL%TCv&<s);ZS@xX4YBeoJ?QQ+O_$*'
    'xVfk#z2!<ON-b%KDXd<!`l!#vwLOe?15cp1(LO$>9g^%ZG-#KcliV_^eEH^tYjj;NyZ_6q7B+GkqR$HpG<-B|aKdxA*uJM+BkvOA'
    'tub~uRD4|7)D=^?c0A~|TB8>U-2(1kgz?QLl}esNvQm!N`k_pmg~&>4zRZRjA)jRnef*zd<T+)#Py)kWE7Bx$f=#5UY=uI!r&^-<'
    '$DkD<8bR+laAyg}UbLH()kOCB2+koIc5E_^u3fZ7l3-@db~1moB2N0d-;+VW@e;U8+rBq)A~BXUr)cw{>_Gu596BrcapXR5=421P'
    'XATpio68e|n*qnQ8}k5HJj9fU1aMF@Bny=<6q=qnew&(*PFRD0#TphuHUsjRzgwTJqJw*!sUw-!4BZ{A(&j9qEIpvP9JCymqUsLD'
    '!CXP>YQi@P%LP?YcV$o=Yf+7or35wugg)pHR?iJGQw%a!)2hx84@?BIv6<6)Xew&ovawpp5TfwR=B!_z*zRjLUu-Ni4#$?Om_z*l'
    'TM2^XlNEkrRHk%6y?AA+5AW=^H?!<<k*}Fvb?C)rdm=EoX&XW-NA<$@cy_6JLmZW>OTQB7*|P1J)HCC2zjSp|oy{QQw*O6p`&sXh'
    'DKRl1%!>F&H@UqGYxb)c_X9<kPIm$IKw6?*mpk_EE2q`#R{?aV>{{$9ugXNFZZ$t;lqO81m4OH3M%1Uebsq@Vga48|EOYJ6iH&ZI'
    'xb*P4c}L@xLDkNKDR>t;*I*X*O>{7hEHa3Q&lKzjQCS5b%!=4<Zn(%|>Xf53MsI1mTal2qONw^Ie?cNl7tUyxqaT`E>WnVBT$}7j'
    'ezjd{7KGE>p|-J8oFEII2<Ezv+5P0o&u@Hpd)$0QnPDd^MttQ%vb5eLWBz&CiLP@k1k<)rF=UX#X+z)Ng)A8u9sikV$o03l%bJ@P'
    'qwr6|NFr<{YG}Ftzir1RS_+zVlILw}u(x)mi+=sDS|dHRQHd;aR*Iz>JrSzu$^I?#VNrJcOoM#LZ0z8*6rIi1fqBNwmA~Nh5`tvc'
    'G(kE{!XJb8X}fB!bWt@VcjVPaa^fehpSA)yvfzSPW=*z?C5^;X0d>}foRacrO^ZGW-R|5usf%3sM&5;t=@+Nz>i><ve7dmzKUz#^'
    '*g95ab;lOiyO=FCTT4!A;pG!bsJp`kRGZynO>R@_Hsca~)$g$KmM(4AR$eQ58)nkOG0{JpMl~vZm9{y^Azwm+DZ2^80%IDwM@3_~'
    'ZVJ&QEr7&tOkxRwA3^^!fnKLtk4t3XZpAmF&g=)Zs0eb;?swr2T39bwzqf`Y)-AiL6Q{gE9y|><jS`KHrrufgUN>@9Sq-`@c0@e~'
    'oo2FY=A#%HU@o#Z7arOrMUwK5s@hSuIp3&wryDg+-9{nuVB^!Q{TJL!RUo}q?n*G!Q&usv?Sgw{=jFzpoBDEdn|+#IT<t#2=(6sP'
    'L(^8t$26M5VS;d6dH%a`jaD8JUwWgQ5pT|FePCAfPPBF&(p6H4rq^4wb3o}yeYW0~hwT#b+%wz4p*$k5x=@n|dJemtBz87?LIVl<'
    'u$e`D)YYOb3~Vk6aV~!7GZoDX<>eVy7SyIoV7ow0BMREZqPO4iBJj{%*3kgMUPcy3J{6nI5--i}`Zo)?yV>_gSjcU#5XlvsO^sfd'
    'vATPJz1rT{kNPP|w3|8uu9M1p_!mkd_nsl+Wmo%{3jbp}MOeDq7NA2;&o)tnTINCj-WdwpMPv@Ex6K8KHClQ6<p2T2C6a};%Yg3P'
    'M8<P4&<~lCe7K44HUccs>?T|!v|M7=Wf5CmlxW_CbU2n{x5;Qmlh$a?E(-3Y(>$ZpXv92IbExKOo#|8Hiw`O#y+h@t?(YYDpb=p+'
    'Zw<&)@F(;=S?qs`FV}dM?qMxvyUJRV8L!T=t@v!VSj8<7>u@gqQ&+E7h#ledq^9f*q#`rwa(#|Ifj9}IwLNqJ@5z{^VXazASi{y{'
    'hw}@He5K*#nm+i`%Tj^eJH+_LW+get;e{lQMY-6;9Y)*-S|aLNoE^CTO)yfk2}Jrwx$vU4FUleo_wMe5-*xU5usEh%HqsoB3)CQW'
    '%ElW*b|I9(eD^RYSEkO$auL$E`(QZS9*|_=+O}8$<6-0adDHes&aW6p(5B|<I$W6w5x$Xob*3;XUV_p_tmPKK&6g%HA9>EV?&cy-'
    'SYHaKfG>qfgNw{;yGp?&`=0d;y*+6o{3d~H6wahJ5I`26>aV~D$P=j2UQdRtZ*jgzV5RbqIl`a2&cEqs3KM^M;lR(amU7i0Cfs)x'
    's(_eCgx>ZGZLErjJ|+c@s-+A7j6s=Odl7z*TGXSFMfa~SOD!G%p3Y3d*zAsOZCX8HzQ~@Kjx-h2W)He|HC3bIfvY^&Cbmn7MuCOp'
    'cud%z&XO9nuuKL#ISC~5Alk`&ZZrN-Eg%W#d%||n8XhybL~Y_yd{fA^7Wa6XJb7l49l;)U58kg*wnZ3qIBm{uPE$e3Q~Gg58PS6z'
    '<W^w?*)Y}GQ|;3{TKrqvk1^>QgZfFfkL4BLT-|Hf=U&pT4Oo*YH8O~Mx+4*3Kl#ER{U#ArzJem7doj++x7dqkAioFCnU5`vcMG4s'
    'Iao$0@KOCyLb_?F)}38^dK;{KvfUppZ6F*mM0`<OEYMDvl|wwD&S}e=QM?Y#RVaeC<s0+fX{g=Q1Iy)M7{VbUNZfYMCWet{wvd}S'
    'snNqwjeSpr&66lNbI9U;W6=a8V;_Y@Wb0m)DK>*(frM^Vm)5%LCbzP?T&~}P!BI7v#|E>x;`UZHA)4r{49X2Bm%uUoX>o70m)&P*'
    'MZ!u-RsI4^VSD7s&536b<{AW<xaf~^^HG!R5d8ub>>E$F@}_(cY-O{Fe{3_k!!+<n1wgd<G?#Ws&;JWd>_V&azaaUZNMjB-m+nKk'
    'I%b9^>6|X1sp`%tJTD~*)z}&y?d9LB@g~(b#<do1?lBNIk|`ssIr88ZRpM*ky%*i;mLZ>G8=E8497xg-jC!dH-5PEhMog!;pQh5h'
    '1p_asuHnk^uI^%LAZi2JnP)yH{hY6j4h~cKt0zF4WFad(!Vpi-)MliLn?umEv7mrephikFtp@n5He6sw@Plpfv*N*TB9|iLLH`<x'
    '_kiy{ZF<&-V7z48nSq`ynF@UmY*J9uzseu6@s3fOChS-;n=6pj)A9yneWWx^={KRb#*Jd0?nhuk>=EoaOCc~Iz1Pfp3dxHL2(oM='
    'N<BM?B7&b){mG)xOi@-Y=L|oD<iih3w!3c~F1!1`mhnd$o~`y}!^M586Zg{$NDo{$4N~kQW4T!ZD6By8X*k~F;=YL?j@v~%175Qk'
    '{6}WRY7eJC{HtiV42i-p*0nOd`oStwgX3yIJ=L)F&ORcnYTG1!R==z;d>B^eT`j9tSkRO_1}n9r&4*M>oDZLCd~zFX-KGj%mJoT<'
    '#OutYm2=gdt|X%xjnJTcGn3>!RTl1>-g@DRH5&5*>NX7*ciLW~K__~v4BaX9;wfPoeH*H%T>TY%ny%T2SLY!U7-o;>MeQDC&ZlF?'
    'l0e(OlN2U(9s0c_dcy{8bjnQbRBQT{a<wC`>SSqOmDYY(drt0yY3T)>FC1lK-Z9(<Xut*!Nx}W5<`{3{ux?WE%`)ruhWQcSAR6~L'
    'M751i8#BOV)i(<`v$Os;tE0O;OV3KI3{v<O=57-s+`qwaj9BXoZac;<ky#0Rh$=+gJ@~{ZTKdz&``Qr)3uDmUSeep@Mv|-9L@+i_'
    'KyZ#OFEq>BbPvx*(Y~T_nse%Gd(Bx|iW3D7y1svDgF@re6pm!MZnGb^H`Y$fk}~6{xlx)=gIz;x^t%z;cH$f3K{+y5NDKcXU2297'
    'pBqZ!F1j)kB}?YQ1pmrLN&Ub&`$`<T!OlQBGY1{r*fgE1%oh)MDlxJ<wYtmqvk3#LFcnej$d3(Wb7=YwHH)KlDF_e_HHJT@sIo*p'
    '&25*@K;`W|ZJO{5>jQ%{eb~?NDs2=oh&8vxx8>^CXQqII{29u}Gcgiapb;&nbvbeV201w08VMH`?TXs4NBRW0PC2Rz;$UbdQ#$I#'
    'JZ@yNGd*nFKitI@bUhU<@hSgF!*B)GlIS(Fewa;8UcJK$-l7^#REt(oFIeKNq|ud|!p}Y2cJC4>fD@V7o25}Jh*mvL1(iJPGg|Ko'
    '?dDheuYyL5Gqh2Uu}fI9kjnhf(_sK0|HFDf9x>(1^XXmjP}2^Q0h!4h=94@XB&g$Zs12SdP#jhW%6I$DB15~Wy|wbPNz5K08(P@+'
    'q?$78kz#>u7tFfP>JX_`Zg$@geGE{TIab*nt$Ew;XhhBKR>n=Bjt*dpjNB&K3Y1i5G@#@L0z;xE3bj5D9`dyuZG5#@8g-;g?fwu;'
    'g}Q|BGYFdGWMQ*1m7DxzjyS)|wz25A=q7Xhcx)eyI&rav%o6&=X;pppr2fHEvHC;c8))%r>qxx#tyadbYKuCk^fpyynK6%L3)F-z'
    '&#rD~t}Qr1BsNoTDp2sv_IBIctRP2Y9TgNQw-@N%XE%jU_5>W%HP-EV9V?VqS~qEZW_fLlIr>!2Ieu|b#>O7A&8FHIaoxKu+ZMTI'
    '(?k<<kBKa``fAsW4f(FXy7#jhl?&0e`^X_4v4!G|UNfk?HAr&X<kFDcXBG|Q$BC#r^E}hVD*k)z%V#MS<Y%=h=`A}l#15XMDrtD&'
    'Kk=o<pk`MV%V84m#}+X&5V*9a*G;;<TT{`#8gR}jk}=y-M{M=A#o(8$p*I018-bx+8k<3ULw=87*Rp^B>sk>ZW`jP5wUnR17H)Vh'
    'tiB7M${fq!=!Z^cx-fU~oWHS~h&L%8s-xlN9{7W-A~W@NT+hamo&oOD(&Px1Hntd!u4Db(*HZY~?Qj9o*l7BZ*DBg;hsfy}kBq)}'
    '8nh0y?s>66^Rp3?RwCcqHIDBMPUHHP#uh?ZBeEx35vom;dnT8Q{=2k_AFd4TYx|-(j_xmd^<A10uSx^bwSQ<KIJ^hRft4AeY#?p*'
    'Clt_@&Ns;JW^*WJall4*>$C~|W)U`DOo-b%DDRRgR4ytOLuaxnMKpIy9AcihkJ2)%)d)AVn?%gybjAGrv@Y?bhB)D}%xCiUP@u80'
    'Se-XFp=5MGu-KAZgsHDwK~VYO6DeYapA+$&FLUjnY<$i!5TK2aM5jsyoz*hCo{dd%gZNpB5)wAfNV9fU&)(Pe#qlF^*d17k^hz;*'
    'd#Pi^c}CH%r}4Y2O&CWxBA?-P60hUnc92;?Zy$x<75<|uiqXE{X0&z`vYBl9$MIW2HJtU+ZR}^5eNdo@!9<XfenCEpIFDLUJ^08!'
    '*`?jj5Rk5pjow{*_9)6uab0h5fxSgnOdgBH#A9yXTUf5l*th7vQ+t4f&F>MXf#jS%G}g-wCc#6AA@=aXKJD<w!yehPApFjaWDl{e'
    'EC$(Ah_R$%Km;U;&O%1pGbk9avA~t!@EHP+&oZa%)L3Wa0_YnR+F`s<{(6d)*o4FpI~;{Q;Wsd_p@rHf@Zq1Ld3-Lc+zQw1nY>?y'
    '=y;hv$x~)d>wkJ6sgVGFpod)yDT9I$+^)BDqacZ{Pi|VSlynS3z-(oENMir3G@d<z>JN|lCc2JsZki`}uu6I{>TwSzMEy_J(F)7o'
    '(0K|EJoe2Dl%w4IZK(Y(%QO<C*jT$cT>VSQu)%>c7%4qcGzXm2P4Vz51kai_cFS<#wpXLzUHaUo0{ORegtKKOR3Lxkr|(#^22Y31'
    'QEu6z%~Wnk?C>P%fXrzo=#~?HVZEe>vQ|d3YGnhWcGeTVcxdBi$^{U$Yc3CMm*Q-b4<Y5WcO^E0n%;7A>D<7Xcfe>edOSp<uTY_G'
    'oF%=$?^ZrHyy-SY?;l2FN6e3FR~K61yy<I<2!o~GtlkYSH;vU8o#;yB#g;Fy8?EA5WUFYl-1?b}A$Jh~DR4+m^Jb90WnVZaZB%n|'
    'GtGg+ksN4h(^1b?EEnSKiNxfH{LGAVZD#i-7!CmV)Y6*|?gwR2^z^_C(?eYWY9lgKh3WiNAH|{^x$lj9h*Sz5^fgeoCoxbd{}x&x'
    'T+rI;N<5h8HQCA7!esU5Cb=MA^@0-5I#BIFuMObYgy$TC;V!S1Vp$h?&v6zuVpSr0Us#rOK-XGyuGYbXvk!I2JCK%q2<?Si%@Jgo'
    'VD#U#&G&4&Nqd_dob@f3%Sr;(pT_W(rWM2GueQ-%RAXps2r`Mp`OTMZaq_XJj3$Njj&@&o5Klu#eO_%5Ge$m@+!L7>a%;>x>fPR5'
    ';*_r)mENAah7`0yX?exX_+ig`Cv26)#CGwQRBdth0;c`yEte?kCLGBX&?Za11Zt~_q{FM6P)iuibm5VM@M&>aw1?#DV1ZXy(`Nsb'
    'U?57JKV8~$>y*uE&`rvV+p<5hjTwT-kYt1Yu{QG^O7NK(cC_zMR=~Ja?S~bm_F1(3g<|K`{ZqilYUBlT@S97c-sq~0j(HVvHea)K'
    'ZuQ@oHFWxA*WiT(z8i$AOPH8HNH9iZ`0xbn)c5kOgP%9I2-sP~u|J2%JLJ5}tr=>yAmMZ(aXqV#^_UgMeWZGOvaEtVn*;%FaAFN*'
    'r74}s84ngA4Df*1o7T|DgH9oK@f6)ov|YT6Sm|_I)5Wc2%3_8s&ZHOXtvu~2UK92$)v#o=kN7uL(c(k6{37=uwk(%*%AjsxDa6N!'
    'LAF?ATydvJ(VHR+V)oTLoP7|bm9SAzS!{ANIZ@AZqeE<MvZE1H^p@uYixOzd4p;h#Mh&qgJ#@0Q`0mlr`j`}gw@m}_q<SooXf1rx'
    'iA69E;4jMHX43aEEt6T~E$m%pl?7IDuAl$mvClYaTHs0?zJ`9`d?5RF=@;~{&%dC1GeIA5J`%?(gzcGFU<1Plsj|4c^x=Wvju@MZ'
    'J6tO^9TW!u;mu=k6!|ihV~(~uM-H+B&j7?kZq(9|J3L#Py;!4cr1_DfV@`Qmb4d0uXoH<dU>f2}Kdgs%{KumH4229*3Zl8aL9RaF'
    'HaG+R)4o=&Wwx=s=|5DG&Dth=JI1p$gIeBJ^l0FlV3zOME(1<~AAon|L}inVKz7tLadjMXXAQ}OGh;EBkCm<W%8V<Q=F%AIU2M!d'
    '<!Gv^wf6oDCt4daf@Ywr_}aQZT0n3ZPBy5W8!e1O_((;n%BA_z5wGSd3v_ywxCOPMgCqQ9cf)vI9rvP@3~9A6d<pdFucci^uL?B<'
    'n1jg1$=VBUGP(C_Un73k=glFIg7<e0%1x=&J`}S@4Obb{Gx}&_gI4F>^0mM0I0}_X(s{Ktb<Nf4&DvL5*T`lbZ})U*c)s>TT(CR5'
    'YZc4JoreMxvH<8R&ukrnlNT7d3&}ZQuk;FYz}Bq>7;5}ghZzfYcXcGkUP{Zs#C*}tcrQ8Yn;**vo$lyKbpS?wANg&m?NydFMkAW7'
    '%mW5;c;7<lWI5C@is>22f*o^_6-a(9cE3HL*RT$r#myxUFLMF%AK240mgG%*`%ez8*Jzw!VX3uG3eNpI%F=P!SZ?n`U^S`;FEz!&'
    '#7<_xtrhK4*0v<uens7U7y364FQmoFoTRwIF1C}_^rlD6o)w>xqb7*0jqZbPQ(5_BlN9=op^6#q0#npcdqG3LmRy`QnY?&rdCp?w'
    'mo2K=vL@%~$sOdJssJrna4s_d6Smb~$DL-y>_@jQF+zBxtzx@=IqLJJrx;a>RO5`U!R@KG=%urjY+cwk7lBn~!5w^hmhPG8R^MBN'
    '%Id-7c7~f&{wR0Nd8iVFuat#%#3Iimqacfq&&}<uoQ!=21?{IO&dj+KQ1#&l7VaHmHprjc%$AYPLh<o3coe}gt&Ipt^9M4)bkfTF'
    'VBCHc$X3T2KBcUe(nEN2IsLJb)#kmiU_WvvaWQ7|=BG}a?}5K1{;xcHGur}SlB#zI|MA%DpK2b>(QMJe6?8P77fH@1r1m!~j2&(k'
    '@o6la*?d-5qU@Ftfe9VWW>2RkXdEW%MJ51uY=Qhe0jS4d24orY(e|DFmhFFwpGIV<+Eyi6#k-OgCzQ8W>sh%(mMbO=LbL?8yvL`x'
    '21K2k*PnK#e${FTE~uhS1N|bHNZ&#>FK(Y4FPSgXVo6OoU)dgODih4nv#pA61)I^5rmAqG2VU(1sXigXJ+WX|n9X76U_(e6O&~zi'
    'p7rpOKXoe2Lzq)p?_eb%!@3+0Qb|6f2!18mXM#S_*!qkF=qVgYJCL#^M4{e3h^)p~<SkQrE6}c;R$MG>wtm=ejCeQD@eBz5S$jO5'
    '#dRL_fGw+>)krpLi4n4gJ#0a0?BGiIoC&_Ya+n=QNYKVA%bSaB%JkSWB!f(LYk~%&v=v6>9FWfY+G8^(pU$8Cr8^}#SzN8pChCoM'
    't&+QoH+D1Ca%7dJ2~lZnH%s}28lABsw2}QV8uxqTa3L%2yj?9Rh;!+J&+TGHFj7o4N*#Ew=3PSBFLk9xj=pHDd{+~wEWyAnpuWd{'
    '?ac34=4N9QcFP#%XzIema?YDf-bKs12lCn`JsZ2by6|+;0gOd(otxy}^St|HPt?5GUB>KC!A#NrSnKT>M6Ywom*ZkmFNQ@sDo_eI'
    'gsIn<D5kq38a$IxKDB?fOMQXc#l6$wimi+$YnhIB)nyyAOQd-dI!t{eg*OwlPO|gsOs9BCi5B<9ptRrAX;?KWNZ_Pt#2I<%hu|*P'
    'WM?swBUpsIay7Z3%ig`q|K_3kY<xv+TdwP5Hp1zO;@vII9`Yrj&3n~4zO#D0d)#LEVlwc2lBM<3inwRfbBM^(>49{)=06=9*qX*o'
    'UGX&CMxB#sa=Z>YzgwAX?tuPM$?L3L)^B1`odL%)uo$BAE*&>=<;Q|iR*xs8J}(PO>@;9&6Wg@g*Z-YVoYCat@tcXwYWF1E%YUF3'
    'C(Q#Chpq1W8l`gi(jy#JjqK5g*L~xG&}9o$MQu&&SOty`pTg5lGCDd1GrqH1C4tbNFURDG)}FfSY{Pk<s<Vj5!yi&IE407KwY^4D'
    '-rkX5<tp}IowIS8JiAw<jJj#zX|t3)*yd!lKsC(rfTRd_cWda9a~1jJ!9kPxN~B99Z8lIfo|k4N3;kID)7rZ&$aKCKx`XNVq}9xn'
    '(#n)bmqm&tfI4+Yn3=%#oVgrzDadGI{FU)>ZS$k9?45V~uME=+fk`Y_@`%r{MwGqcFyA+leQ)8cCzs=7!vwM26tUmr`tvu~4G8E?'
    'bfoJtFY|0zxQ_1iuN2O+e7#09nkmx|tuV1~=8)|0Fdd!t-m;t>2XZVN8J<&&=V|duOA-x{b0i6N2obI@S$c4nrh&&mR*(9kNRsnJ'
    'I9ZYVAb-S%WA?0y)@+4QJ6xvuI4A`B+w7fZ<mu}+Twk{70P{eS%6qI8X-QSXmz|@kHcK=DnseZdS&e?YO26(Oj2Ln>acOsp4V!a_'
    'z@g-=&rC3HihIp&2wjOZ<FMx(E+(vM_)(n)D>3>ll`(BoaTt866xMADKei_*BmE(zMio5O__K{+IpyYT(?4!qt(qwk0|<ag9Fx;h'
    '=#zlUsXD3`?5Z#zndf)Pct;h-BSo)8x{!TirOT5_Anc+{n_W6gE@f4**{XwP%V3-4MM0SwEK6QerPojo#-Mw#waOfKMFz2S=X>ps'
    'cjWcLdQlU0yMNl4CD@DOMSNYEa~Sni&bwol_m53wx^(H}H@Y1#o{nw!cj9)w7M0L2uNoc9U%|x$82n4ZY<a}p)KY#<;t`VCW)qHk'
    '_|7l3*hb0YnS$6S7MxBKWkxDY&zV!~VBg(EQoL7Ki->qG*UJpL?KkTcUQswQ!o(LBr{Q3@p`sglQz$C@v+naRCn^3}bvSFYZH;Q*'
    'L@yGa$3wNGuw2?ACy~oHQmXJ2*R6`2*oh<4ZtBv<=*d&$6i)bb<+><*wQHR@kmG{~Z3HM?G}bZ3dDz|muTqH%!kf*<5XNW=M)hkK'
    '_gd%AR)s_0R&(d@mag+n>anmOc=ADE|5%&4P0i}lLj8X9L(;@swS#_bzolql*7;&H<1<bkTwcrlzVoSdDF5$mS1mXUC&!<9+(rA1'
    'G2EfTXbGC3ph%512hO5je~F9nK$7Y3_o{;a${I}j;alXWD^+=kZC5<yEe8Sj73&1ssyNE0I>tYS>&~}$_Uwr}(>+BKlmbz^zS_oK'
    'KW;8|h%qqd+7~=Jox^HfNVw6X(aU8{q2-42b&|?~epCud7L}yGX5mrPJ4AHm{CBg*JTzJ5Y3g{y{JG%}8~AtiMzsgO*?m>o|I)Wz'
    '4X{~5^@rCF&VwwU1vz};xT^=>6x^jPjQ4J0>mXuY2n2x4#sD0<|E?|3zjL^+>zRE#F#S-wo1z0SpOHKYk|N2Enng3A%>bb2A#69q'
    'WxmU)2k!!>4tJuNL-)L-u!%)xe_YjQH#Qy_%{>{T|CRlmP5cF;!B)tDa5vH6apgzd8Q<239LXy7m;gt%k^XS8xcNFIYi!~kjwL=R'
    '*DY5UYQByLksOzg(a9hWc5=$Tkq6SU$Tc@4Gh30M$T?fYXha44nZXk_RaJjP>zvlT-elnR`ktCVCMsUThQnUw(MxH|(%?!O^h{0d'
    'kygGdtL5jQm7{iEhc3qq@I$5{GqNQz=t>6qqI|_4X4L*N#S%a;d@2lDuxPVJdshRCaj=rub)vRWAN6-4KHIQkI6;}Yi5e~*tmuyG'
    'W>>qXmM|O9i+&(iw`HUKMCpqm7D#E;++5n;XAYxHMW)!T!E#q>*H;sga3rutIJ}XrE<vVsLq2nqRXiZrweL(ty=OwvLbcr_!t~Rx'
    'jSIt|WYsX<r8RkEJ=BMV5i)SQes2y(?|5JNo9U<4OP|^`2^#TR?Sa3uR7emTNCNy<Xf$Fi?H`+yh?8An;>SRHp>c>5+Ex5iyPW*l'
    'IYE-Mv3lT(vGB2<+bHK}Zi_eh2t3{Sj{4EYMpoqk{bC16QxWiu!Dn3+9+v6%sv__5nhzI+_9k7~!)N53_#(ylUIQZ3wvbD_RA?bW'
    '(NK+TvuVWQPpybs_8g9K9W0VkNCG68rC^r@^2ZRU``4~7(T?WP5c@(6jR2*94480>qY6yA_qHZt!xj#uzsYOsbL=szJkG~(EZkk)'
    '?Xqn9)1aiGkVq0f?)>lS{-U%}!6CY`K_%toHgs(zEmD+pX&t%AilfWy{4M68@a1mG(WQgkMwn;Yqk}MD)p)P$yxNOh1B3ik)Z1{<'
    'o~zwqmqQ9*FWYCb`M%)nImE>DV&@E4-C$*Hcuuge@Hd2`Yc?n1o@MW6r<h)B>rlI5ANWujwpMCcf&*T;YHD9BVqICAmM`O~1oMnm'
    '(gU#CJ*#g-w1Z)#@NSh@H2%DWw%9$oq$0=)lV5TP`ZN+06J27gIGSnf2ENav5N)&aX|rx+CJ+B9dRmjN-GFa7tjN9|1h>m|v)5Br'
    'Q(a!GzrvGz0=;7RiH$ym_d#gEIbB<gP81dVMQP-ng{P&9&rG9wZKFB8+mX9Xwh0_;I!@7aqkIXLUow7@MnvjbwiZ1j_iB@S?LPDh'
    'c3OeY52gUrXI@h){C&Gv7$0kLPb0JXukQDXx{qeWF75zp^1?WnQ#Qz5FRLA}+RA<vm01OS<Y*91;)=N^-((pJS1BFZ`Qesadx&%-'
    '0ofaO%N^amV^0_3cmWunV3=>!Q$D0fPj1RLsnz%cQ}`paYA9=J3z3pg`6A(DAFI|z|3eju(<v*gm%*9_f#+;C+r=o;%&b}Nsp>3R'
    'QEpcmkWW=b4Wfu-S~zqzbvd7~xtDTCN5qBNkY4UvWH)Rsa`!cWHpSY;n0oJ*h1YhRYt)XtV&h_fb3eN&T!}70>bZz`;NqyHz_1b_'
    'P>?tE`3SC;T(>Ws2#<U<=z%gF)IUvMv&cCgWq5s~4=#*K1I>O<mxk=vh)WBojobj@gsR!Uh?y#@A;7b$YbHK!VxpC$J=%4j&aVID'
    'S^>*b`e6UbX0Lh{QYWUY<|Pdl<RJfs3dzXk5|}!$Uj#~jHZ@_8LZadlT-#Z@PT^ru0Me?7`a)0;+YpH6e{A2jD#&a_Zjn1tz7+O{'
    '@J3eD-P`{ZhdkW{ZMnS=_k33?IYXgHTo>gX5V$M9_>FQ$=>#jRlV+yl8?`<S1lE0NBwm#;!hQP=Lgr?k$W|M`l&l44@~DbymjVwR'
    'Sxu<DE1Qe2>rJ6>)~+cO=%Dvh$+iDzOr;gKG?kRL)v_Ovx=9&+R3iGu0z1nCWzZQx*~<n*f95pr;q!16#Ov^PUplsa{3E2;U6N3@'
    'hd)y_VI`{WTBq%P-h!tWJDG*ySs&)FC8WA#u|I+NwdkL5kZ`%@Xp>=7n^N+Yiic5~qeKsICiE?w(F%%nQk1RG-AiIfHiYot-DUFb'
    'j?J>bbu`&!HF=vP!R^#|@1vk)O|j#coPH}Y)3Swk#LBJs(X7=#8{Tgld6e2wqsa?Cje&74b%t5w%H;ngMg>csG`F7{6<86Y$rt!R'
    'I>eJe{HV5~1@O#OOYQciUFbg+<Yh@U<Q*iDN#r&dX$E$Uhjyo#T;GJ@rEK>`Ta1p^ez<A<XDCcXA6iq&&LS+kX=G|D47c-%ImB+y'
    '?1(+p$b#abm!9*}s)An3|0!4Fw_W7$52-M#0~FHfGcxlTc8dUSn0-7O(fg18ej-ZKD62IGIZh@+%(eI2%6I+fKE4X7d3rbS5*q3X'
    'dteK8fV(&i<OeOZL@^%zu{e5nDPF1G(<tk-)lV{@j@^ovUDoC}sD%t6y=XCn$O`*VtnWw+TB3*a#GMpoMwW2M@2vJGlJPzPiao{F'
    'B6%3?xq_%@8n}9iL=!bG(m!qYq|7wTwA>bP4BzWQOhIc|t~k7ta>JzL$DNt~!m9?@@H=Qzvl=!zvO+|#(|6=zP0#uKr2gp0)yV-V'
    'z%ydhwTb>muEC$R+1j0~B^>Y&3H~!rP@+KqHZ0SKM365{0zcHLQhT9bnH%>XZM0R?PSRPB@)T9nY;x!z7nkT1Gz<8cuMMIO5wk%+'
    '+LI3LU3&|+;s0Px-(;)CEWfzChSq#n*F5^xol3|UbbmAXLe@7hR$an?m6fBX%{3-gAwZdqE>9}i(yeY0L5U+344tp%=>%NVjrJV%'
    'qgzm2m6!NqvV8Hd56fCT3FW#?wJ0e)rYJ1}Ku-I@^=>-`Gt4c^M`TXQ#rbOtqMR7m9lW;<(>+Pk_?L;l9ob<*uFXT2CJA!g<UC)7'
    '>rZzBbpX8t29y|XXb67O`bApxN1ppvaD@ad!T$@3T1IQ1q0$EKE^oiHo*$JQoWVA5dK(XNMXme>UvW~0`H4w{%?cF2bm_7sFKp2`'
    '*D_JpT+kumq>sS{T%c39&ta=0(nLu17)rwZMpIt0*`-#yv8lLaldZM-3iEopm*BG3VEUH_@}~m#E`5L-{8IJz2eUT|)VrXBpr=K+'
    '{<D>;y#gCI66KN$r89%%m&y@bZ7$7n<s9Nf464q}jlkSyvynbLn=V!5DI1nB9dE~plj7~Jo||mMHwN^-*+ihs(}q;nv)Qb3ajOi5'
    'eV-gt{H3NOlp*X^&mQiXa%3$F6YQytcE>b%2M@BxXg4WjQUDkCe1Xr8v__H2naD1mlEZf9F9yOlonn)4`B^*?Z(kN`g>S5V=pT;F'
    'giWFAynnW_?IB;&2B?DHutA1B@1bhl0`lPCzPU0f$+1c+AD>PA7&o#H6&n#8xjGiy3COiF=M>FQH_67)dXSs;dub!}Z;8UcDDMp3'
    'fcX{_P1y$?PjVbA8?k=|MN^HIITCLOd^<PkGDYssVC0jmMB2HrL8Y_8m)x*z_swp!Yjwsx8rts3a?X9AS%cWb)V+~Iawo+Ab)=2K'
    'no-i;ErjLJpq89TaJKA4B`^MyZOcfjnx|Q#lg6@5QVF?x){AG|ZUfgbO9vLBKUJ)01v(BS!|`KLK6A+A$L_#h1d2vCZ3Q~U|4lOR'
    'NgSBvx~+_{>Q71BXVnZ#khq#E<?L*5BDY!e)-WcRXhh24dD|rWcG15Rv-!H6;zt3vd?!=wxOxcI>6=UT*C%aJ6OH=8_SuxZ+%rqu'
    'lG)wChc+hG_>>cGjkG^*-y4%LCzN9G$+DB}wTZj9n*9pC(;w+sp^+xWhDxBT05E`sk)F@9BQ_)k8$PDyhB8tbsIx*sr-Q|tn|cU-'
    'Yd!8Tz2i@Tw55y75U7pX{2Zp}OP_ssZFf^Nj6Thi-Rmnoytd~i&^rQ0b99_~(esKf33&||$LDzKMEqHwM5oq9E`2fy7pdoOtK=QZ'
    'Fta)W(szhCgsqkPj4TnNPI@vljKF2^gDVjYeKRcgmIS$x>Bd`5VGM3N_G)B_<D>H59zy1)6i?483qkRT-EqAcg_#xY#6B*Zel-6<'
    '42Luqed*)jM91kRR1lYrD@$dmE+mzR$+!>d66ixxTv_Zu2pgWY75&|5nw_jzgSTn&1sPi}C6(32IG?BturXsdRSBbAABO<$Mal}9'
    'c!Yg$c+FvgH1gCyBUa7x*?Xxvk}NLezC!G1!S!Tzqoj(`jQs=sejpK0+U}X=oU^jbnFF{INbaS|sI4y)7~j-Zr-(RJ)xHO3lk_zk'
    '3BFVl??j7~giU(14IwK>zPLe@=rXJQ0-;B+A07?!pj15@9zOoe*#4T|PM_N?=EmIt;{oTsk2onN$Rz2avm0e+fy*tMr5!mMjfl7?'
    '4k_BlnVFN-!*zALM{yp5qo)fYx<BZwBn0}BgUH=2Gv&XFRTs(HpP=U5<YIFBi1^UTdy~j)V@qLmKNx5gDTAM<+z`u=sXK60>`!h7'
    '2L*JfD>rgz)<S&|iKl#fNiwlg@IWh{Ky`86h#<!~_<NG$K(>Swrin0KIlCWC7#D|&$(O?A2Z)h^gUc8^f>S()3C}>~8jG}tZg`fw'
    '`^8|IPxUldl-1Ff6TimG52I6CRmwjy`-KZ(2{u(Al)W3DxWwM5E8=rtT6*M=9Wn;(Q42w-RvoJGtwOhW42<`Z4j>mFhw7&e1AxlL'
    'RO4!4pl!hXdyXC!Ony2B(@zPj4)!br6RKgP&O?iCoj6bK$=0c@0uN|&ny6*ec*ybpBUgFSoD?qG52@GL{taL*soHioQt}?w2t-{8'
    'yBNZ<&JoyusS)2e&&*U~?(k<)CaGj6W4sOsl~VOCSaofZO@cPDT_x0}GC?U#fWIlNdD@2Sx!tNC?;M5VXjwi`s|LtXE&A$Wo4Gfs'
    'L4ymdyC^~_ddeUUjY{VjjMgK%v=1b5EX<%6qDOGVkj;Xry-TvLO28*)p|T)7m9NUxEb;zBgX&jW%~Wz^A+@4q&v(`2FBT=L>Q{mW'
    'oLU$tc<uJ-qInG$;xQ-pu)1`VA4tnVImYx!`a0@uwhGwgP_L*_fwK%&=-$TWRlpjefns@US31Jk_?1-hM|nj?0_qA}=88q8?@OX('
    'BF7|)4enWk+tBE*!{M(y>0V|J>FB`x{@Sv~?PXYK_-5Jbkdme%mpYcHTo7L#)J>a)a9cI&rV$;ltQ<T;bpqw7b?E`Ux|@nTiy9uF'
    'U!R?CnHLGA#5rW^hJ2B@(moFJX3Vk1dnbf_bbcYZDU86~8Ao%s(c8Yn@RQH3uK9)4QzYc1m!DKs!Q*PHE$YMeL3>pPnT47m$t+ie'
    'RlybRvxfpw6A0c=Id?g{?^w2CcU!t`xVuc*?|&y_o2o=hb~qMm7w*M}ySczdhYp>vbnC^`Ac|R{fb-7vL3g)clnJt{`#c7(EP^Ha'
    'osXU)ZLUVq)v^iy>Io!8zgmvT153ODe(0%IC71)xkR4BMmC2O6Bc*6|oOKd&r+tq+uDFXZ;q0p@vG~{hM@xGld(fVpbhp|*jy6yn'
    '1{_P7|Bdt#51)1Je-_yGA>wq0D%lJm?r=WwO_4lUcCbe5Xyte~97=DlO=wk1^bO8S+>9@&TQ$o?vul--<SQ}`S7+>ve+Nr^U>R!1'
    '8f{HweWlB}G*)>Sl<Hd;anQf0b}}+iW7%q3O^SSdS`WcGWKztgMPrtTC2wl}aF;xoy7GHeOS+4-qx#Cq0qZ@;$jYu<;tTSqlFJ?~'
    'R9#?bH#ZHEg`VuHS<X|~e6obdg2mUGrs$I=RBsKNjIi@yDs;eM4*!3q&{7>KatC_Dc$W646;t52WfunmF^HskqQB%h4ZfyTZLr1T'
    'y=YQe!%9cP76$GvY_dZa*TF6&nv`F0U?#u85pESept3ZWaa1wb=Pqc?+@IrLpFY}Mg=p9OKyW&?@p9gLGfK+d7~hd<mUHH2v&PeW'
    'oJme7XBITOxv#IznqKtguAU66l^^M1J@#g!zc~1(pmv0fm&uW%#iYOv^6EY(<7NBrP{m)vA6AW6UC`2|3j8#5!PrM}yOy64fTBvg'
    '&u#$;@r7)n-;*DIpQ<J)sN?T!;vw_CWs`|uALbT!H$(vqi7z~`^k6OB2`(;Uld_RKRj^rXm5{?st!=_LHCl{I2sv1$m1BjytS^7&'
    '=vQew0c$k1M69olBHL8I$W2y^+=(-EwwI5SQ0#C8>oiNRO%*7J8iobNHj(ROuC?<q>o2CW?3v@3F4!HC;gSb+&$8q~2hwIU=c?qd'
    'x52$s!l=6?Q{}V`nc4xhe6;GvQu6U9*<CC9HnCc^5lYPV{AL$Ben<Jhtky&(MzhU058SWGbjxOsQ{7M=<nHD+?j;v(6d3Q^u3fc!'
    's?+LC4A)VfA>}rH@y#g)Y>SYuKml3vsda7FtqVpiiyMSD16h>>B}m7b>GuFqc4HAyl6gEJGq$Zj3%S@z%>+~EGN^6NY7b}|yhKmU'
    'nZHj5zvy<2l;as%WnVliT2xl;<_~li0|SDVJ@b-p3KEqoiDyG@&@K9c-#r|M53QTKm?s!CDq3vK4E!`kbF$k|WyuYD@9AohYf)v$'
    'tVahar!wxI)n9p%`Y@a=YdLF+tcz3NXx720II`MkOwuKLemrf(Brzr@%x_}cP1R&5%T&zXwwwlKW-wYf!_$quEKe3;XR&)u&XBvF'
    '^64BMCrXyx)jKk_PL?{G1bI(Uv*Nj6WN*Td{2UICtq1!Z(&JJ3hA-c8t<a>M;D$JC2KGzCWpCX6XL8MNIaHoO0G35ssvdc4)F3^D'
    'W<+fHceT7l?5a#%#l=^))qTgOz@`m?2zu#N#&Gb_3v5(Tt?GS8$4*rS!W<zw(_r)gXT9>J`{XN}=kB&;+qqq6OiwstwWv;&(+_r~'
    'Sp`e;M{o9}+#CBQzgRqF*b7Hu_O)7*@w<g$Ct_*Jl0n~n$}m{!*52LLsdS1~73~HH01s&#bUI+TzG1c6XWNQUT7h|!E``QNu5km#'
    '>zS&2L)<2BF1`F*TScI~+^S*@?^$4lcmcFj%Aq4!vN}~awVQ@D60aoBfxU@r<`eDXHZ@$q%idieVCQa8C=;icTs743sRjM-r9E6V'
    'HEa(-V5m*+VxW&K&9-F?M+MPoD(%Ugn~H|1oiJBRR+ki21mSeUlzz{t+Lv|Av(SFMv0|YYC0V!oRO^`2N}}jQgcso3;^@j0N`z15'
    '%Ual{iGp*oMaxNSpD-n^Ne<~<HE?kwFLmt2l<TrFE&6(|x_IJxPhA#<F1Uwm<|HRK&FXH-)&JLunGdb3*64(xiiKODOuC}ptTR=G'
    ')(YjG_TyER1I(h8UH7!nP}sJ`VCg<+ZR^^}4IMViW9Zd@W!&8J`EMYmNXF6KrtEJ1c&LQ(Xk>=9Wi^G|BFfuY_OY*4hipkGs@)t0'
    '09{m|=yCj6h8=M`0>jRxKqvscct-tIpNdySu0<0m*QFyZ)pCw4#HyM5(RiK6D{9Q@t0Aw`fo<BY-6;Fy;NbB+iT6;Vt<6HEXln>x'
    '>SWXOjTCJDo`r%(@EfwD1riqAJj0>VD!Ll0xiu9LM<GsyQs8(nwR}di)iH~G_)K<mW}{U0l;uldIRE6Q)?AwIA=Xm8ePnsx{_WTb'
    'lA9&AYO7}X>`vPP3s+sB@unC}=}FaF)yinF2do_RE**~{M;i(<@o)rvxWG&mx3hV31fPQ~uNBf>CgRuKHRZ!A!nF*3)H4`X<oPlI'
    'NNi^9O9El#Wq!K4e5bN=nA#528Ev)p*R3f&O}G@%K8BLb8@CPFpFUmXqE)3WI|l6#Na;GnCI#ioLMjSLuW_rW*7-pFL{g(=Zt3zJ'
    'dCs$rQ;RvB#P^#J@$vF2q*2>fkU#%_BCS`X_9Ik2w2YFhf>d+`cYTA9@18`gI#`AJpp-WJQ||*QV$ASRp^@R1l<F$LM00EeBC)6Z'
    ';RxA8q=Gg3u43r!%8JmGev>$4k)8RSay2y}IoZ>RjN)?W2>)jp;n|3Dzb3iD2lWsgHM4BORbJUQcijZno!S`tOZS_cHsvbD9p{sk'
    'TC30830lT_X+ZzZn;K7%C(d@T?zq_6=Me)lo0q2A5BBj)IFy|*iD1>rYn$xK99Uj2tmLSh$;4l^y_;$v<w<KImU+Qo-9aoxnmzm5'
    'uUz+Iplw@@&USlaU6^Q8jy=#%S6j0ZCY2t###V@@mT6BZl6$dGQBIqeKNBOxJ}wucMDZT^H>j^FT)xreNf`m~<==c;Qn*EXg(mmf'
    '+^jA?TxXEn@(8bA?Xing3SnLSa8oaKn@($#lVFkbbr8@72Hj<13ST!6{}3+R$b#A%TbEJI?iTcA=lalUm<alu)=N(iLlF=5OCw|I'
    'm27e+pNGxrUQxo)O)Se^oh*dtEIr#I>j;~jo_ZIyP9(u^6#YA1VRScHcE;GEMYwqGvD)bIAgbIcWjbz-in)f)oYA?@uoU~hMDO;E'
    'p3FHyq(7NZiV^NPlX?3!IT1<8ig>nfN|Xq)<e^H1-xx1pVr0vJ2uG@0x*aJZA_byHO#H<n!LMTCmRoWw&mZe@NDP!M4k{tNDNx6N'
    'DnB04ZEzpXGyIR|@Z_9=WvPc}bUpfyf1UdaVc)Vl@(7rH+DGF^rVQPa6=TW9GXPHetr|)NqDBrz?J-NE$xK9Z1mpXuedKIZcb{$K'
    'MpWOGMyrSa({2)ud^+Y47-w}kr-{U=Ex^d<8fDBmi=4n<iTCNQ_q)B+0GN}hvqx$wR`%CzNznhzaMyElFRDfHC+>nmB&B=y#bJ><'
    '7?ja;N}V50Is8OZk~YVR-DxVd$`WZ-#dtLifZgfq{3nDtq)x0sBr)p`Uk;*a*VNu1m!>0PJXXWmXb?3vaxvP(II~jk$@8?Oz~220'
    'inKAijjGyl3HVWCF2R+xGbujoS!rqcA9)T&d4r7(eP?0Yz1#<b<wQvI?l5EL_S}VgHVvUg^SNQ0(YDQOw46($glo}8_f79REPnXC'
    '4z`JOTWL7z22a!!hof4nVvGKhkfKpy=V+anSI?Mqr9gLz&YBM~33xUjsDOJKj(0lVDy~sm*~aj2((x}`<I-Bj{Yj<g8CXvkL>0jq'
    'E0O`CZaC40ZkkXYH-%TY5o1`NN^IK7m>W0ub{*Kp;%njyROc6{o(5Fn3pCi&?-wGZC6#w;ugS%0og6G%Z4??k8M~>nDAktD=18a#'
    'F*6Z^P#veI06cBt@{*_cF50IUyUCV5mK*3(mJ>W%t<q)X4;#giBu!Jt#a_Y$<XfA)TWH|u6;oRqC-WbI)GA`6x=l$={qI89-05P!'
    '3?k;!)klauEg9ZfHX&l~NQVqG8VN}-|2re@C;3<=udAoUR(lC->YE~uFIFINZz$8@#FbziV<s*zupdB8e^J4tV_m7#wCQRyDK+Ss'
    'V|I_WJ@o$3TNPkKn^oj&HBeRK2E6l@ZN0}M!9q$)K-@B-OrC~7&EAN?2!o+c&^_mQJIJmjY9zbI_mu)n@jMK|*%BAKM`Nre(tHX`'
    'b2t_+(qENF(6U;DIO<_f&JQ=<kKzGzFmzJ^cM6o22U?|v3-`U=cr+B;1DZwDqE0=+F$T?b^t<F~CrU^(Lp#LVvGJ;pW|suYLV1bh'
    'HyKf8Cv2m-G)mZ*v2~lnnu9$z?%@*83YK4Ey3l^z_%?c%6WW2d#(?!va2ipdUv6IcW~0$o0c1_^9u4Jm2OG<-;3tGjwGF*3b!2rM'
    'Go&R4j9BJ7Tq;i@m$f17?pDDMz_OIqzlC9iQGb<ETh+2Rft)KoFKHPG#+#T1Y6^H8BoJL2s`#KqJVm&LqkBl{=kPfd9d+59j#^pR'
    ')7|}asDdATRMAeC)n%{x!5bIvCT}rnQzdL*-pC8?qWQ@g%voFNgLV3_GNbw(1Zde!mt}HCxJa!T*FAw-Zlv${@du?CGrZonu=W_j'
    '>i8Aj<wx9)$olr3J>4P{oeqHB(!J&k?u}<+PdTR+pAhABBVzxgPr|L{Wnm5TaPi<asPUM#F?P2J#YHVpnN>y$(%oE{gGNeY7AxY;'
    'D5r1KKk=Un9>L#4(~#lPA$}#<if^Xm_^1|#WGPnDB0IuRs748rPUed}vN`CXS$YRD=C)HUSzXbMj}wJ9Lf#x^$0N%BNyADP3JK?W'
    '=heeriqvL21-+cn`1+Jh*WKkpwgkNf$zt!=-1aGg$6lK-*$nI5NZ*XqW|d)}xUt_PW=>0cuTo;ktD)VEr~`0yhg~n<<4bYShXwaX'
    'Xg0xkRO^Da5v^y91~^RETI4rR#FnM)VU}yP0ybDqB;}nu+2eCCD_^E?w*r9J{TF*4d>2(?M4-pyr$9CWAdf8vl@n%ttH8xRqPRIb'
    '!sZ${r$&L9<%MDW(u8+@5l-T_Y*NHKeh;>-Gxi#LxXJ~8?)i%TX&-`m`(O=w<%iNK$6+*-5DjrQ9^NJVxyc+SHut;bhr41lKDd7_'
    '=#|rJ%`Eg`Oew7BK~Q~!$ILfu6Xh|Zc8fKg&N}j+GEDA+qIXv;aV8Zy@nBL_TMjy;W7hRq3O|!J+55Lws7YS*ZAi5bHyc!pgDPq6'
    'mc3GOG^>9|Tf1{&1Nqy09>j@(V`r%4UsY7I4=Tm7tjY0_&0IAiYq@Ef_g(LY?u}$k0gJ5^#5C6}Lw=M~qb4FUBYz1OT1*!ys~KI4'
    'W39{EO)0n=+Q(M@i1Um7keTlHHMfY~L0=e?Mhm(|Ys8(97^~E>0bZ)nCii;=V>wQ0C%94F8s39ii*t$XZiaQwA>;0*5Ud4XTD?3E'
    'DZt6uBv3+j7#oTxMV3ncLzMKNd($TBozb_K0p}|ckKOKvCFB;?nFsgEqf~>w;*Tt-Wz25x{isCdPMp?0=Iq|6j)uo_c~XZ!;MP44'
    'bE7Bnu~mOHB}6wTKXE^eQSB0U=@YryZwSdI4m3>|2M%~oL&oN^ph>M;tD~O<Brj7hIbhRZS4R9dN_X@$MT;s%9xw6YM-|cz_w?*('
    'MatYo<gkbR9R9L$zNhH(x2Wr?n!2jXF2HvXX4qTSRy~-DO|;cE(#_i2oNIqWp)}IpE?X7dR$7XPcf!3%BhQ9glk=@x7R%(?ybm{#'
    'g#uMeX&n~5j`hR7Bi6m01V(!`OA%wJGtD+!$M<k53-)!2lCzHWKd;Yja`Q4uT`*`zwr@+4Q3)SjiS2@7e^(p|C_$*F-CcR$mtSp?'
    '0L1Y^-6K_9eRALQq5}gXr%*d>VGrlqxgnb+u??@`M!OT&mE~fy|F{b?n+xmgQBmm?T-j({BfAGGn<me;(K&e+?yWY<kk9I&u0y>q'
    'dZNGTwXt%?A9qjRZ>rU-nT0MC#TyCJ<cXSbD%}XpEZoLmbM4B&tP)t*kpdVX4e}$#m9`oEUm_=Ta-A$6KhX=^-qTMVn6q#K66)D{'
    'f`q~7CQ*i;_QP_y)gtRduK&pqk;O%R4eHoJ(0)V^tPhIXHGv*#Z2ENq(7V27ix#h3cCpjosC|MQ7ZmQ`#v8d0EOtzp35Yhf*{^Jz'
    '@t><6b23KBKW#LJc!k5@9(|l_IQXA$-@|dD{`5^t`(dG>n{c$u=yyvN4xE;~1nt$Zv`4h_$^X$mW8NsN<^uc8A}IR>Bd~P>QK@#g'
    's1Ba)*U+Z0&5T}IrFO`pG6+U5beWgtBRQFN_o+QV69h$ot6EAjl~T2~yt~8J5LBm4avFn-FG_OBtII)>lz!J@NWoL&-L*0ye=^Q!'
    'Ig57t!;Nn9^UXt~!1vny0s37xHD?s?X=)1hp@S=$m)me>9MthjP$>`3@~(d>c^57a8#95*>#IF7n<xpwU?m+j*L-~=OGyu@r|&6O'
    'f8~$>-?bq&ddFsqKDBc9NH#|rYGPsHJ<{)((zRv@!!Id@{@2#I@V1I9LHM^Cd%)lac3|XS<;UNp>#H7ibt4^VPfp^sVVLQzu7`}F'
    'N<+8a5Z5<hLg7u~M0E*sU$bT21q0VI<_#@>R%MmAT2@(XnxtKH!oK`#J)HX#eW*siSBJG;%kfhxRF~(i%4qI|nbZnUYMXYCe^*Mb'
    'H`ZWhGl*~sS(Hk-zj2qEx5lir-qxsn^LaV>>A$qqb_2@2JDuZml10Z^)#=sG&w#R$-GG>>wpTi$)q}=JJT;<{x3u*R3&NUT-L*lT'
    '$y?!*%WQXIHdkhAlhx^B)QWQr?Hz+*`2!*M&_URoGjE}m+k}g>OQl}y;VZM8Fy6SA_Ca4x4DO3Nu|YoC$&l*s<?LkV9Zc(BU^}vI'
    'azMDAw9Qf6%M83ZJK9TpgAqTrmod-|GDou~m@{&`cOah}JyPuDcQwV7Y=Oy=uiaj)CmYu%f@fssgG_80NlyG%Jnu@D<5pXw;3i6l'
    'tk@hS2a`y6sS<L8jhqF+En^}jmzbGr_gRyKO*>42`7D}0G=*%XBkW`!iQBtmr*{W4qSHibFMF42T2L%=Mk1-_M|P2B_pvptTpiVr'
    'pF$tG!xBgaGC+7meKuv%4JBxg$ZwD%{gN0<Cy)dt?S6k2GPFX^6-aaT{vF008ksCu8hu;a<|G-B7JpI{yjj`j?u}I<M=^WX3D-V!'
    '`T_e{7a6w)+soDX)hZn*%ixSSBpoRi1W;snZBa!3q$@;3)8??hWBjIOY|~t6;ud9m9#!orKKh``B??IRB6l;-QBC>UlGNR2bFr^u'
    'PIq*7BnIeWM6qi7?mdDPy3=Q>fOgm@h~Y&(0!Zw!R~MB|6UrE+R?Fr^7~Oy4C!$EAVSz7jQRfu&A3Yxdu<E+KRfNCOIuQOr?D0uo'
    'nFQ56tBlo~KW=6QDRO{j3^tkjQV{<Kg6b9AQA3^L>iV}jL|qjpSuNL7PR&D;YMN7o8Zj=KY70IJxbyCGvK9Plg}?1?`j=Wblj9_v'
    'Mi^jAm%HKlNVaOG`O0D3R3>d|O<rjY`^q}2F9$UXhS^n07jt1<cI;KvLZS`<^vhh2qZZNa@uH<)h<Od#TXHiMD`%0dNZTfL|BhTg'
    'oUuYf@;u76tAqd^<HrbemVSYj_Isrw+TY9mR?nri0Z}y<qC4ia{m>k(08%`gZT211IoltkZS~|Sw))mPqBT7ZRt}$)ME0ZT6$bX0'
    'nkaPU3llXQi_Bwi(x_g}G@kvV-Z>>+nMjgOgIkgoM&lv@j6t3K$_FPdX9{&<+NIUu?84DIDgirO_w%*omipuWVwIPm1@c}jE>6%8'
    'CbC+?&><?hOYpd^r?Jg<cRIx&HOY{{N1YSf;^?Zvmpk0cIu4Pus3TF7J!U6@u^ukI=7QO~(W4@v&V#GHoBt!6`&}V~fs;yW*q(BV'
    'd|*Iyt52w)YP?<wnmWY~tvUc85bo~vKMvSaC%3<voF1(v3MDrKg>}@LdOCebKeRN*h!!)sT%Cxz#(}Xnc9VjA@7W=DBR$AN0pJh*'
    'EHVp-^6i})!!wc6TVym*_1>+F*^jE2B^llQ6(oHHl9h<L@iUYY=(v&yRQ95b5kR${&4&A*4Vd?_nr8aSs}l`S$y<Kr`8_$`9{K(s'
    '4agkVr@MirOk>VjSg`|KKR}utc*$DlbW@EstT0ic1bEC?I)Z9%Foy0R;8l;k)=#gQ`!=%~KLXy^ciFeDT;hq!wt0^<V!|}fX&xd^'
    'QoYikz}9DymR8KwM6-~4tZEoTHldRfZ`J{^4!96M^>jGSaOz*Nl-wv+GOg-X9pV&+O~8Wszu%&|5r8{YN1W0dd<l_I6kt?5d(kjd'
    'GMtydSa2zQYItv(M+NxE-1~$tcY3N3Prao*(3jxswu3*NS~fwol7lM8_Doya7wla$8#%6LHPv?0M(qksH?s&uyxByMxQ=PZpv(|c'
    'v^8Ml_sUTsqUdoc(f_r-V$WF*eh7D)X&wBRV*f0e0Kc3@3#GkH?C<KwM)jG>bJc;++hCK*$nDVpb8`h&+5%J9=9UPH6)@03yfwih'
    'SH?|~fhwCRhuywoFRJs#kRN5HyQRxp%LBYM>+mR?-(Jlfs@$-)bd&O}9=%`b)P^d}b=cHXjepxh=?i5yN0c<%i$`t)uh1-in=wap'
    'KtGjz<7)Y;o+l9>GIkKw!ayNml=VU!@C?*j9gh`oD2~R@u@%qzGu3AeeU+E-ifA{SjcA1adDd4ixcq2SMiF9$41eBFq<sd75pgEi'
    'OfvGxz6%1y4jwyT+Os0|+T?l&xz014({X5m!unNa!zGLZlN^WDv_K)b827%t@0J7IIo$1Jk?ddzNDHgH7ed`wKM#i}dk}+iB3b%h'
    'b-aU(0o|10BnTgN-zK{1qt1s%bVxt?<^AJ{**`KM-8}oa>Tv93q5CO^c5-jCKr^hNedX{P&%w=%#o}pQlD$YIlZz!}@uHNj*+#0J'
    '3&R0J#xqH}cGE?ZVfCTYNqxpEa&?1|oTR2t)$H!{cWP!O*A~n@9xSlA%_x<_3>E`z%y(vX0u)415ocms5l?55<;v<qLsaQclZkXX'
    'ktQiKen<Xxl!29WCetKmvH!wk7v7M(TdQdb0n$*j$O|XTT`AaRT}199Ca}`XP^RBz#-O*18-I_jL*YNavfH@KHi_{wI$=p;=O~9_'
    'NTVM++<tIyP(*f>KI;_gA3xMk*m09w(NOL_l-IGfge=LLF6qhKpAImkC6)L?%Z|=QEgDPxV4JKVAXX#-geACSa<XMON-VBh@Q<iS'
    ')`~s7O8PYwmazz6g4zsh{A203U)|{Oy6kM6?)~xQj5B)~lQ1Oat>-TGUv`Iiw<c&{ZqSGvtCA<a6@?q!WnL!5s(D@A>uiS`xpiPv'
    'xpAz&AlO|YnR~`|vHiaIehL*RYG(O}oAcX-bRu?aWez*A^fl2wHXq&O&P3F~1yhv|sHa(JGyASBFAk^$SDnC$$0QT#A-|_U_)`UG'
    '>6sls#(pt4_~?0x741%}9EI8KnXp<hc#D5U=1igHeH7TYCZ=Q>yX}%>)I#K5VR+o)6DxTAwPqXP+fjUJ8@Mrz8K2|ZP43y#48<pO'
    'F+$NaTn*<0E9WN=HTWlS-z)4VqSo#j5x++ltvZu!>74@f&|x@k$bml&#eUO@=so4kIG$eZ6K!<b>+OYQcI?&$3?na$pFI1}>uY{*'
    'H%>2#G7(!W{4PLelVCO^Po5d>YMuQ47_vuOHh-t0kcX%KY%uRHDlzHX9<#qoXu-_*UNH<Rr!{bdwlEMmq5(h7;M?KPMUd&&`sXv2'
    ')E1v%M2GQeU(D2bm`sFnR7Nu~ol5vLRuoYbE757yHiK$YB><D;%8}9eg!bj&0{wDDB?RO^Azup@GS0Okh)|p@bQRTHz_-aRM=jYp'
    'rqp$E?AVl9Xwq{1da=Vs-jHQq)4WsdQHiOQc8L${ZWQw;6D5f5p?uY0X@xq6fP4uwcNG+c4?Ve*y1!F(bJ@19Y8<p+<XuolTBKhs'
    '-Np;lE}k_NwE^jW#4=S8e6gix2)|G5&FavUEf0IF^!4zy(1`DVIHC8iwCXhl1Hf|j_iq}mW7F}Uf6!E3*#cr#6^&-E1vA~)bN8=U'
    'zJgZvzs>q?OcdfP_HDkFW}@*&DH=aArs`p*#{F~Y_pd<#A^-QwNBMLAQDr0swh*h`jrJYFuFBYWUFj(Q^iO-2{Xc#n5FG'
)

_HAN = re.compile(r'[\u4e00-\u9fff]+')
# Common polyphonic phrases; remaining readings use the single-character dictionary.
_PHRASES = {'重庆': ('chong','qing'), '银行': ('yin','hang'),
            '音乐': ('yin','yue'), '长安': ('chang','an'),
            '重启': ('chong','qi'), '重复': ('chong','fu'),
            '重新': ('chong','xin'), '下载': ('xia','zai'),
            '行程': ('xing','cheng'), '长城': ('chang','cheng'),
            '朝阳': ('chao','yang'), '厦门': ('xia','men')}

@lru_cache(maxsize=1)
def pinyin_table():
    import base64
    import zlib

    return zlib.decompress(base64.b85decode(_PINYIN_DATA)).decode('ascii').split('|')

@lru_cache(maxsize=512)
def pinyin_fields(text):
    if text.isascii() or not _HAN.search(text):
        return ()
    table = pinyin_table()
    fields = []
    for match in _HAN.finditer(text):
        run = match.group()
        syllables, i = [], 0
        while i < len(run):
            pair = run[i:i+2]
            if pair in _PHRASES:
                syllables.extend(_PHRASES[pair]); i += 2
            else:
                syllables.append(table[ord(run[i])-0x4e00]); i += 1
        # Unknown characters separate runs, rather than falsely joining words.
        for known in ' '.join(syllables).split('  '):
            parts = known.split()
            if parts:
                fields.append((''.join(parts), ''.join(p[0] for p in parts), tuple(parts)))
    return tuple(fields)


def _pinyin_word(word):
    return len(word) >= 2 and word.isascii() and word.isalpha() and word.islower()


def _score_pinyin_fields(word, fields):
    best = None
    for full, initials, parts in fields:
        if word == full:
            return 74
        score = None
        if word in full:
            if full.startswith(word):
                score = 72
            else:
                offset = 0
                for part in parts:
                    if full.startswith(word, offset):
                        score = 70
                        break
                    offset += len(part)
        if score is None:
            score = 69 if word == initials else 66 if word in initials else None
        if score is not None and (best is None or score > best):
            best = score
    return best


def pinyin_score(word, *texts):
    if not _pinyin_word(word):
        return None
    best = None
    for text in texts:
        score = _score_pinyin_fields(word, pinyin_fields(text))
        if score == 74:
            return score
        if score is not None and (best is None or score > best):
            best = score
    return best


@lru_cache(maxsize=512)
def query_key(search):
    import hashlib

    return hashlib.sha256(' '.join(normalize(search).split()).encode('utf-8')).hexdigest()


@lru_cache(maxsize=512)
def exe_key(name):
    name = normalize(ntpath.basename(name.strip()))
    return name[:-4] if name.endswith('.exe') else name


def display_name(window, names=APP_NAMES):
    return names.get(exe_key(window.exe), window.exe or window.cls or 'Windows')


def fill_text(template, **kwargs):
    return template.format(**kwargs)


def _read_text(path, encoding='utf-8'):
    with open(os.fspath(path), encoding=encoding) as source:
        return source.read()


def _json_loads(text):
    import json

    return json.loads(text)


def _json_dumps(data):
    import json

    return json.dumps(data, ensure_ascii=False, separators=(',', ':'))


async def _optional_rpc(api, name, *args, default=None):
    try:
        method = getattr(api, name, None)
        if method is not None:
            return await method(*args)
    except Exception:
        pass
    return default


@lru_cache(maxsize=64)
def _glob_regex(patterns):
    if patterns:
        from fnmatch import translate

        return re.compile('|'.join(translate(pattern) for pattern in patterns))


def _parse_bool(value, default=True):
    if isinstance(value, bool):
        return value
    raw = str(value or '').strip().lower()
    if not raw:
        return default
    if raw in {'false', '0', 'no', 'off'}:
        return False
    if raw in {'true', '1', 'yes', 'on'}:
        return True
    return default


def _parse_patterns(value):
    if isinstance(value, list):
        items = [str(x).strip() for x in value]
    else:
        items = re.split(r'[\r\n,]+', str(value or ''))
    return [normalize(x) for x in items if x and x.strip()]


def _parse_kv_lines(value, as_list=False):
    parsed = {}
    if isinstance(value, dict):
        for k, v in value.items():
            ek = exe_key(str(k))
            if not ek:
                continue
            if as_list:
                vals = v if isinstance(v, list) else [str(v)]
                parsed[ek] = ' '.join(str(x).casefold() for x in vals).split()
            elif isinstance(v, str) and v.strip():
                parsed[ek] = v.strip()
        return parsed
    for line in str(value or '').splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        sep = '=' if '=' in line else (':' if ':' in line else '')
        if not sep:
            continue
        k, v = line.split(sep, 1)
        ek = exe_key(k)
        v = v.strip()
        if not ek or not v:
            continue
        if as_list:
            parsed[ek] = v.casefold().replace(',', ' ').split()
        else:
            parsed[ek] = v
    return parsed


class Settings:
    KEYS = (
        'fast_switch',
        'pinyin_search',
        'learn_searches',
        'show_monitor',
        'show_topmost',
        'exclude_apps',
        'exclude_titles',
        'custom_aliases',
        'custom_names',
        'desktop_dll',
    )

    def __init__(self, path=LEGACY_CONFIG_PATH):
        self.path = path
        self.raw = {}
        self.aliases = dict(ALIASES)
        self.names = dict(APP_NAMES)
        self.error = None
        self.learn_searches = True
        self.fast_switch = True
        self.show_monitor = True
        self.pinyin_search = True
        self.show_topmost = True
        self.exclude_apps = []
        self.exclude_titles = []
        self.desktop_dll = ''
        self.version = 0
        self._search_index = None
        self._legacy_checked = False
        self._api_loaded = False

    def _rebuild(self):
        aliases, names = dict(ALIASES), dict(APP_NAMES)
        for ek, vals in _parse_kv_lines(self.raw.get('custom_aliases', ''), as_list=True).items():
            aliases[ek] = ' '.join(dict.fromkeys((aliases.get(ek, '') + ' ' + ' '.join(vals)).casefold().split()))
        for ek, label in _parse_kv_lines(self.raw.get('custom_names', ''), as_list=False).items():
            names[ek] = label
        self.aliases = aliases
        self.names = names
        self.fast_switch = _parse_bool(self.raw.get('fast_switch', 'true'), True)
        self.pinyin_search = _parse_bool(self.raw.get('pinyin_search', 'true'), True)
        self.learn_searches = _parse_bool(self.raw.get('learn_searches', 'true'), True)
        self.show_monitor = _parse_bool(self.raw.get('show_monitor', 'true'), True)
        self.show_topmost = _parse_bool(self.raw.get('show_topmost', 'true'), True)
        self.exclude_apps = _parse_patterns(self.raw.get('exclude_apps', ''))
        self.exclude_titles = _parse_patterns(self.raw.get('exclude_titles', ''))
        self.desktop_dll = str(self.raw.get('desktop_dll', '') or '').strip()
        _glob_regex(tuple(self.exclude_apps))
        _glob_regex(tuple(self.exclude_titles))
        self.version += 1

    def _read_legacy(self):
        try:
            data = _json_loads(_read_text(self.path, 'utf-8-sig'))
            if isinstance(data, dict):
                return {
                    'fast_switch': data.get('fast_switch', True),
                    'pinyin_search': data.get('pinyin_search', True),
                    'learn_searches': data.get('learn_searches', True),
                    'show_monitor': data.get('show_monitor', True),
                    'show_topmost': data.get('show_topmost', True),
                    'exclude_apps': data.get('exclude_apps', []),
                    'exclude_titles': data.get('exclude_titles', []),
                    'custom_aliases': data.get('aliases', {}),
                    'custom_names': data.get('app_names', {}),
                    'desktop_dll': data.get('desktop_dll', ''),
                }, None
        except FileNotFoundError:
            pass
        except (OSError, ValueError) as exc:
            return None, str(exc)
        return None, self.error

    def _seed_from_legacy(self):
        data, self.error = self._read_legacy()
        if data is not None:
            self.raw.update(data)

    async def load_from_api(self, api, ctx):
        import asyncio

        previous = self.raw.copy()
        values = await asyncio.gather(*(
            _optional_rpc(api, 'get_setting', ctx, key, default='') for key in self.KEYS
        ))
        loaded = dict(zip(self.KEYS, values))
        self._api_loaded = any(value not in ('', None) for value in values)
        if self.path and not self._api_loaded:
            legacy, self.error = await asyncio.to_thread(self._read_legacy)
            if legacy is not None:
                loaded = legacy
        # A settings callback can arrive while the initial RPCs are in flight.
        loaded.update((key, value) for key, value in self.raw.items() if key not in previous or previous[key] != value)
        self.raw = loaded
        self._legacy_checked = True
        self._rebuild()

    def apply_setting(self, key, value):
        if key in self.KEYS:
            self.raw[key] = value
            self._rebuild()

    def refresh(self, force=False):
        if self._legacy_checked and not force:
            return
        self._legacy_checked = True
        if self.path and not self._api_loaded and (not self.raw or force):
            self._seed_from_legacy()
            self._rebuild()


class SearchHistory:
    # Store only normalized-query hashes and executable names under get_cache_folder(ctx).
    def __init__(self, path=None, limit=256):
        self.path = path
        self.limit = limit
        self.lock = threading.Lock()
        self._write_lock = threading.Lock()
        self.items = OrderedDict()
        self.error = None
        if self.path is not None:
            self.load_from_path(self.path)

    def _parse_into(self, text_data):
        data = _json_loads(text_data)
        if not isinstance(data, dict):
            raise ValueError('history must be an object')
        loaded = OrderedDict()
        for key, apps in list(data.items())[-self.limit:]:
            if (isinstance(key, str) and len(key) == 64 and all(c in '0123456789abcdef' for c in key)
                    and isinstance(apps, dict)):
                clean = {app: min(count, 20) for app, count in apps.items()
                         if isinstance(app, str) and type(count) is int and count > 0}
                if clean:
                    loaded[key] = dict(sorted(clean.items(), key=lambda pair: -pair[1])[:12])
        with self.lock:
            self.items = loaded

    def load_from_path(self, path, legacy_path=LEGACY_HISTORY_PATH):
        with self._write_lock:
            self.path = path
            target = path if path and os.path.isfile(path) else (legacy_path if legacy_path and os.path.isfile(legacy_path) else None)
            if target is None:
                return
            try:
                self._parse_into(_read_text(target))
                self.error = None
            except (OSError, ValueError) as exc:
                self.error = str(exc)

    def scores(self, search):
        if not search.strip():
            return {}
        key = query_key(search)
        with self.lock:
            return dict(self.items.get(key, {}))

    def record(self, search, exe):
        app = exe_key(exe)
        if not search.strip() or not app:
            return
        key = query_key(search)
        with self._write_lock:
            with self.lock:
                apps = self.items.setdefault(key, {})
                apps[app] = min(20, apps.get(app, 0) + 1)
                if len(apps) > 12:
                    weakest = min((a for a in apps if a != app), key=apps.get)
                    del apps[weakest]
                self.items.move_to_end(key)
                while len(self.items) > self.limit:
                    self.items.popitem(last=False)
            if self.path is None:
                return
            try:
                # Scores remain readable while the single writer persists its changes.
                path = os.fspath(self.path)
                os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
                tmp = path + '.tmp'
                with open(tmp, 'w', encoding='utf-8') as target:
                    target.write(_json_dumps(self.items))
                os.replace(tmp, path)
                self.error = None
            except OSError as exc:
                self.error = str(exc)

    def clear(self):
        with self._write_lock:
            if self.path is not None:
                try:
                    os.unlink(self.path)
                except FileNotFoundError:
                    pass
            with self.lock:
                self.items.clear()
            self.error = None


class RecentWindows:
    def __init__(self, limit=256):
        self.limit = limit
        self.items = OrderedDict()
        self.last = None
        self._lock = threading.Lock()
        self._ranks = None

    def touch(self, key):
        if key is None:
            return
        with self._lock:
            if key == self.last:
                return
            self.last = key
            self.items[key] = None
            self.items.move_to_end(key)
            while len(self.items) > self.limit:
                self.items.popitem(last=False)
            self._ranks = None

    def _rank_snapshot(self):
        with self._lock:
            if self._ranks is None:
                self._ranks = {key: i for i, key in enumerate(reversed(self.items))}
            return self._ranks

    def ranks(self):
        return self._rank_snapshot().copy()

    def forget(self, key):
        with self._lock:
            self.items.pop(key, None)
            if self.last == key:
                self.last = None
            self._ranks = None


def _pid_buffer():
    pid = getattr(_win32_local, 'pid', None)
    if pid is None:
        pid = _win32_local.pid = W.DWORD()
    pid.value = 0
    return pid


def _key_for_hwnd(hwnd):
    if not hwnd:
        return None
    hwnd = ancestor(hwnd, 3) or hwnd  # GA_ROOTOWNER, same convention as activation
    pid = _pid_buffer()
    if not thread_get(hwnd, C.byref(pid)):
        return None
    return (pid.value, int(hwnd))


def _foreground_hwnd():
    _ensure_win32_core()
    return foreground()


def foreground_key():
    return _key_for_hwnd(_foreground_hwnd())


def process_path(pid):
    _ensure_win32_core()
    handle = open_process(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
    if not handle:
        return ''
    try:
        buf = getattr(_win32_local, 'path_buf', None)
        if buf is None:
            buf = _win32_local.path_buf = C.create_unicode_buffer(1024)
            _win32_local.path_size = W.DWORD()
        size = _win32_local.path_size
        size.value = len(buf)
        if process_image(handle, 0, buf, C.byref(size)):
            return buf.value
        if len(buf) == 1024 and C.get_last_error() == 122:  # ERROR_INSUFFICIENT_BUFFER
            buf = _win32_local.path_buf = C.create_unicode_buffer(32768)
            size.value = len(buf)
            if process_image(handle, 0, buf, C.byref(size)):
                return buf.value
        return ''
    finally:
        close_handle(handle)


_child_callback = _window_callback = None


def _visit_child(child, _):
    state = _win32_local.child_scan
    pid = _pid_buffer()
    if thread_get(child, C.byref(pid)) and pid.value and pid.value != state[0]:
        state[1] = pid.value
        return False
    return True


def uwp_app_path(hwnd, host_pid, path_lookup):
    """Resolve the underlying CoreWindow process path for ApplicationFrameHost.exe UWP frames."""
    global _child_callback
    _ensure_win32_core()
    if _child_callback is None:
        with _win32_lock:
            if _child_callback is None:
                _child_callback = CB(_visit_child)
    state = [host_pid, 0]
    previous = getattr(_win32_local, 'child_scan', None)
    _win32_local.child_scan = state
    try:
        enum_child_windows(hwnd, _child_callback, 0)
    finally:
        _win32_local.child_scan = previous
    return (path_lookup(state[1]) or '') if state[1] else ''


class WindowCache:
    def __init__(self):
        self.lock = threading.Lock()
        self._scan_lock = threading.Lock()
        self._path_lock = threading.Lock()
        self.paths = OrderedDict()
        self._uwp_paths = OrderedDict()
        self._uwp_generation = 0
        self._scanned_uwp_generation = 0
        self.rows = []
        self.expires = 0.0
        self.dirty = False
        self._generation = 0
        self.desktop = None
        self._snapshot_bridge = None
        self._desktop_number = None
        self.multi_monitor = False
        self._monitor_healthy = False
        self._key_rows = None
        self._by_key = {}

    def path_for(self, pid):
        now = time.monotonic()
        with self._path_lock:
            entry = self.paths.get(pid)
            if entry is not None and now < entry[0]:
                self.paths.move_to_end(pid)
                return entry[1]
        path = process_path(pid)
        with self._path_lock:
            self.paths[pid] = (now + (PROCESS_CACHE_TTL if path else 1.0), path)
            self.paths.move_to_end(pid)
            if len(self.paths) > 512:
                self.paths.popitem(last=False)
        return path

    def uwp_path_for(self, hwnd, pid, lookup):
        # Only called during a scan. Short expiry also covers CoreWindow replacement.
        key = hwnd, pid
        now = time.monotonic()
        entry = self._uwp_paths.get(key)
        if entry is not None and now < entry[0]:
            return entry[1]
        path = uwp_app_path(hwnd, pid, lookup)
        self._uwp_paths[key] = (now + (2.0 if path else 0.18), path)
        self._uwp_paths.move_to_end(key)
        if len(self._uwp_paths) > 128:
            self._uwp_paths.popitem(last=False)
        return path

    def window_for_key(self, key):
        # A published rows list is replaced as a unit and never mutated by the cache.
        with self.lock:
            if self._key_rows is not self.rows:
                self._by_key = {(w.pid, w.hwnd): w for w in self.rows}
                self._key_rows = self.rows
            return self._by_key.get(key)

    @staticmethod
    def _current_desktop(bridge, blocking=True):
        dll = getattr(bridge, 'dll', None)
        if dll is None:
            return None
        if isinstance(bridge, DesktopBridge):
            return bridge.current_number(blocking=blocking)
        return dll.GetCurrentDesktopNumber()

    def fast_snapshot(self):
        with self.lock:
            if self.dirty or time.monotonic() >= self.expires:
                return None
            bridge = self.desktop
            if bridge is None:
                return self.rows[:] if self._snapshot_bridge is None else None
            rows, number, generation = self.rows, self._desktop_number, self._generation
            if bridge is not self._snapshot_bridge:
                return None
        if getattr(bridge, 'dll', None) is not None:
            current = self._current_desktop(bridge, blocking=False)
            if current is None or current != number:
                return None
        with self.lock:
            if generation == self._generation and self.desktop is bridge and rows is self.rows:
                return rows[:]
        return None

    def snapshot(self):
        rows = self.fast_snapshot()
        if rows is not None:
            return rows
        with self._scan_lock:
            rows = self.fast_snapshot()
            if rows is not None:
                return rows
            with self.lock:
                generation, bridge = self._generation, self.desktop
                uwp_generation = self._uwp_generation
            if uwp_generation != self._scanned_uwp_generation:
                self._uwp_paths.clear()
                self._scanned_uwp_generation = uwp_generation
            desktop_number = self._current_desktop(bridge)
            rows = list_windows(self.path_for, bridge)
            by_key = {(w.pid, w.hwnd): w for w in rows}
            multi_monitor = bool(get_metrics and get_metrics(80) > 1)
            with self.lock:
                # An event during EnumWindows must survive publication of this scan.
                self.rows = self._key_rows = rows
                self._by_key = by_key
                self.multi_monitor = multi_monitor
                self._desktop_number = desktop_number
                self._snapshot_bridge = bridge
                self.dirty = generation != self._generation or bridge is not self.desktop
                ttl = 2.0 if self._monitor_healthy else WINDOW_CACHE_TTL
                self.expires = time.monotonic() + ttl
            return rows[:]

    def invalidate(self, uwp_changed=False):
        with self.lock:
            if uwp_changed:
                self._uwp_generation += 1
            self.dirty = True
            self.expires = 0.0
            self._generation += 1

    def set_monitor_healthy(self, healthy):
        with self.lock:
            self._monitor_healthy = healthy
            if not healthy:
                self.expires = min(self.expires, time.monotonic() + WINDOW_CACHE_TTL)


_WOX_EXES = frozenset(('wox.exe', 'wox.core.exe', 'wox.ui.exe', 'wox-ui.exe'))
_SHELL_CLASSES = frozenset(('Progman', 'WorkerW', 'Shell_TrayWnd', 'Shell_SecondaryTrayWnd'))


class _WindowScan:
    def __init__(self):
        self.title_buf = C.create_unicode_buffer(512)
        self.cls_buf = C.create_unicode_buffer(256)
        self.pid = W.DWORD()
        self.cloaked = W.DWORD()
        self.monitor_info = MonitorInfo()
        self.monitor_info.cbSize = C.sizeof(self.monitor_info)
        self.pid_ref = C.byref(self.pid)
        self.cloak_ref = C.byref(self.cloaked)
        self.cloak_size = C.sizeof(self.cloaked)
        self.monitor_ref = C.byref(self.monitor_info)
        self.paths = {}
        self.monitors = {}
        self.rows = None
        self.desktop = None
        self.path_lookup = self.uwp_lookup = None

    def path(self, pid):
        if pid not in self.paths:
            path = self.path_lookup(pid)
            exe = ntpath.basename(path)
            self.paths[pid] = path, exe, exe.casefold()
        return self.paths[pid]

    def uwp_path(self, pid):
        return self.path(pid)[0]

    def monitor_label(self, hwnd):
        handle = monitor_from_window(hwnd, 2)  # MONITOR_DEFAULTTONEAREST
        if not handle:
            return ''
        if handle not in self.monitors:
            self.monitors[handle] = (self.monitor_info.szDevice.rsplit('\\', 1)[-1]
                                     if get_monitor_info(handle, self.monitor_ref) else '')
        return self.monitors[handle]

    def collect(self, hwnd):
        if hwnd == self.shell or not visible(hwnd):
            return
        style = long_get(hwnd, -20)  # GWL_EXSTYLE
        if not style & 0x40000 and (style & (0x80 | 0x08000000) or owner_get(hwnd, 4)):
            return  # tool/no-activate/owned popup, like Alt+Tab
        length = title_len(hwnd)
        if length <= 0:
            return
        self.cls_buf[0] = '\0'
        class_get(hwnd, self.cls_buf, len(self.cls_buf))
        cls = self.cls_buf.value
        if cls in _SHELL_CLASSES:
            return
        self.cloaked.value = 0
        cloak = dwm_attr(hwnd, 14, self.cloak_ref, self.cloak_size) == 0 and self.cloaked.value
        desktop_no, other = self.desktop.info(hwnd) if self.desktop is not None else (-1, False)
        # Only shell-cloaked windows on a verified other desktop are eligible.
        if cloak and not (other and cloak == 2):
            return
        self.pid.value = 0
        if not thread_get(hwnd, self.pid_ref) or self.pid.value == self.own_pid:
            return
        pid = self.pid.value
        size = min(length + 2, 32768)
        if size > len(self.title_buf):
            self.title_buf = C.create_unicode_buffer(min(32768, max(size, len(self.title_buf) * 2)))
        self.title_buf[0] = '\0'
        title_get(hwnd, self.title_buf, size)
        title = self.title_buf.value.strip()
        if not title:
            return
        path, exe, folded_exe = self.path(pid)
        if folded_exe == 'applicationframehost.exe':
            resolved = self.uwp_lookup(hwnd, pid, self.uwp_path)
            if resolved:
                path = resolved
                exe = ntpath.basename(path)
                folded_exe = exe.casefold()
        if folded_exe in _WOX_EXES or title.casefold() == 'wox' and ('wox' in cls.casefold() or not exe):
            return
        self.rows.append(Window(int(hwnd), pid, title, exe, cls, bool(iconic(hwnd)), len(self.rows),
                                path, bool(zoomed(hwnd)), self.monitor_label(hwnd), bool(style & 8),
                                desktop_no, other))


def _collect_window(hwnd, _):
    try:
        _win32_local.scan.collect(hwnd)
    except Exception:
        # A window may disappear during enumeration.
        pass
    return True


def list_windows(path_lookup=process_path, desktop=None):
    global _window_callback
    _ensure_win32_core()
    if _window_callback is None:
        with _win32_lock:
            if _window_callback is None:
                _window_callback = CB(_collect_window)
    scan = getattr(_win32_local, 'scan', None)
    previous = scan
    if scan is None or scan.rows is not None:
        scan = _win32_local.scan = _WindowScan()
    scan.shell = shell_window()
    scan.own_pid = os.getpid()
    scan.rows = []
    scan.path_lookup = path_lookup
    owner = getattr(path_lookup, '__self__', None)
    scan.uwp_lookup = owner.uwp_path_for if isinstance(owner, WindowCache) else uwp_app_path
    scan.desktop = desktop
    try:
        enum_windows(_window_callback, 0)
        return scan.rows
    finally:
        scan.rows = scan.desktop = scan.path_lookup = scan.uwp_lookup = None
        scan.paths.clear()
        scan.monitors.clear()
        if previous is not None:
            _win32_local.scan = previous


class WinEventMonitor:
    _FOREGROUND = 0x0003
    _OBJECT = 0x8000
    # WinEvent delivery takes place on the same thread that installs the hooks.
    _RANGES = ((0x0003, 0x0003), (0x000B, 0x000B), (0x0016, 0x0017),
               (0x8000, 0x8003), (0x800A, 0x800A), (0x800C, 0x800C))

    def __init__(self, cache, recent, on_exit):
        self.cache = cache
        self.recent = recent
        self.on_exit = on_exit
        self._stop = threading.Event()
        self._refresh = threading.Event()
        self._queue_lock = threading.Lock()
        self._tid = None
        self._callback = None
        self._own_pid = os.getpid()
        self._wox_handles = set()
        self._thread = threading.Thread(target=self._run, name='WindowWalkerEvents', daemon=True)
        self._worker = threading.Thread(target=self._refresh_loop, name='WindowWalkerCache', daemon=True)

    def start(self):
        self._worker.start()
        self._thread.start()

    def stop(self):
        self._stop.set()
        self._refresh.set()
        with self._queue_lock:
            if self._tid is not None:
                post_thread_message(self._tid, 0x0012, 0, 0)  # WM_QUIT

    def join(self):
        if self._thread.ident is not None:
            self._thread.join()
        if self._worker.ident is not None:
            self._worker.join()

    def _changed(self, _hook, event, hwnd, obj, child, _thread, _timestamp):
        try:
            if self._stop.is_set() or not hwnd or event >= self._OBJECT and (obj or child):
                return
            if event == self._FOREGROUND:
                key = _key_for_hwnd(hwnd)
                if key is None or self._is_wox(key):
                    return
                self.recent.touch(key)
            elif event == 0x8001 and hwnd in self._wox_handles:
                self._wox_handles.discard(hwnd)
                return
            else:
                if event == 0x8000:
                    self._wox_handles.discard(hwnd)  # a newly created HWND may reuse a handle
                pid = _pid_buffer()
                if thread_get(hwnd, C.byref(pid)):
                    key = pid.value, int(hwnd)
                    if event == 0x800A and self.cache.window_for_key(key) is None:
                        return
                    if self._is_wox(key):
                        return
                elif hwnd in self._wox_handles:
                    return
            self.cache.invalidate(uwp_changed=event in (0x8000, 0x8001))
            self._refresh.set()
        except Exception:
            pass

    def _is_wox(self, key):
        if _ignore_foreground(key, self.cache.path_for, self._own_pid):
            if len(self._wox_handles) >= 128:
                self._wox_handles.clear()
            self._wox_handles.add(key[1])
            return True
        return False

    def _refresh_loop(self):
        while not self._stop.is_set():
            self._refresh.wait()
            # A fixed coalescing window keeps refreshes bounded during a burst.
            if self._stop.wait(0.025):
                return
            self._refresh.clear()
            try:
                self.cache.snapshot()
            except Exception:
                pass

    def _run(self):
        hooks = []
        failed = False
        try:
            _ensure_win32_hook()
            msg = W.MSG()
            msg_ref = C.byref(msg)
            with self._queue_lock:
                if self._stop.is_set():
                    return
                peek(msg_ref, None, 0, 0, 0)  # create the thread's message queue
                self._tid = current_thread()
            self._callback = EVENT_CB(self._changed)
            for first, last in self._RANGES:
                # WINEVENT_OUTOFCONTEXT | WINEVENT_SKIPOWNPROCESS
                hook = set_event_hook(first, last, None, self._callback, 0, 0, 0x0002)
                if not hook:
                    raise OSError('SetWinEventHook failed')
                hooks.append(hook)
            self.cache.set_monitor_healthy(True)
            key = _key_for_hwnd(foreground())
            if key is not None and not self._is_wox(key):
                self.recent.touch(key)
            while get_message(msg_ref, None, 0, 0) > 0 and not self._stop.is_set():
                translate_msg(msg_ref)
                dispatch_msg(msg_ref)
            failed = not self._stop.is_set()
        except Exception:
            failed = not self._stop.is_set()
        finally:
            for hook in hooks:
                unhook_event(hook)
            self._callback = None
            with self._queue_lock:
                self._tid = None
            self.cache.set_monitor_healthy(False)
            self._stop.set()
            self._refresh.set()
            if failed:
                self.on_exit()


def _ignore_foreground(key, path_lookup, own_pid):
    pid, hwnd = key
    if pid == own_pid:
        return True
    exe = ntpath.basename(path_lookup(pid)).casefold()
    if exe in _WOX_EXES:
        return True
    # Wox can still be identified if the process image is unavailable.
    length = title_len(hwnd)
    if length != 3:
        return False
    buf = C.create_unicode_buffer(4)
    title_get(hwnd, buf, len(buf))
    if buf.value.casefold() != 'wox':
        return False
    if not exe:
        return True
    cls = C.create_unicode_buffer(256)
    class_get(hwnd, cls, len(cls))
    return 'wox' in cls.value.casefold()


def subsequence_score(word, field):
    lw, lf = len(word), len(field)
    if not lw or lw > lf:
        return None
    best = None
    c0, rest = word[0], word[1:]
    find = field.find
    start = find(c0)
    while 0 <= start <= lf - lw:
        # Even a gap-free boundary match cannot improve on this score.
        if best is not None and best >= 64 - min(start, 20) * .25:
            break
        end = start
        for c in rest:
            end = find(c, end + 1)
            if end < 0:
                return best
        gap = end - start + 1 - lw
        score = 60 - min(gap, 24) - min(start, 20) * .25
        if start == 0 or not field[start - 1].isalnum():
            score += 4
        if best is None or score > best:
            best = score
        if score == 64.0:
            break
        start = find(c0, start + 1)
    return best


@lru_cache(maxsize=512)
def _file_icon(path):
    try:
        return WoxImage(image_type=WoxImageType('fileicon'), image_data=path)
    except (ValueError, TypeError):
        return WINDOW_ICON


def window_icon(window):
    return _file_icon(window.path) if window.path else WINDOW_ICON


class _SearchEntry:
    __slots__ = ('ek', 'norm_exe', 'title', 'title_tokens', 'alias', 'alias_words', 'cls',
                 'fuzzy_candidates', 'typo_tokens', 'has_han', 'pinyin_tuple')

    def __init__(self, title, exe, cls, raw_alias):
        self.ek = exe_key(exe)
        self.norm_exe = normalize(exe)
        self.title = normalize(title)
        self.title_tokens = tuple((token, len(token)) for token in self.title.split())
        self.alias = normalize(raw_alias)
        self.alias_words = tuple(self.alias.split())
        self.cls = normalize(cls)
        self.fuzzy_candidates = (self.ek, self.title, *self.alias_words)
        self.typo_tokens = tuple((token, len(token)) for token in (self.ek, *self.alias_words) if token) + self.title_tokens
        self.has_han = bool(_HAN.search(self.title) or _HAN.search(self.alias))
        self.pinyin_tuple = None

    def pinyin(self, word):
        fields = self.pinyin_tuple
        if fields is None:
            fields = self.pinyin_tuple = pinyin_fields(self.title) + pinyin_fields(self.alias)
        return _score_pinyin_fields(word, fields)


@lru_cache(maxsize=1024)
def _window_search_fields(title, exe, cls, alias_str):
    return _SearchEntry(title, exe, cls, alias_str)


def _search_entry(window, aliases, names):
    ek = exe_key(window.exe)
    raw_alias = aliases.get(ek, '') + ' ' + names.get(ek, '')
    return _window_search_fields(window.title, window.exe, window.cls, raw_alias.strip())


def _typo_ratio(word, tokens):
    lw = len(word)
    best = 0.76
    matched = False
    matcher = None
    for token, length in tokens:
        total = lw + length
        limit = 2.0 * min(lw, length)
        cutoff = best * total
        if limit < cutoff:
            # A rounded product can land just above an exact length-bound tie.
            if limit + 1.0 < cutoff or limit / total < best:
                continue
        overlap = 0
        for c in word:
            if c in token:
                overlap += 1
        if 2.0 * overlap / total < best:
            continue
        if matcher is None:
            from difflib import SequenceMatcher

            matcher = SequenceMatcher(None, word)
        matcher.set_seq2(token)
        ratio = matcher.ratio()
        if ratio >= best:
            matched = True
            best = ratio
            if best == 1.0:
                break
    return best if matched else None


@lru_cache(maxsize=8192)
def _score_word(entry, word, pinyin):
    exe, title = entry.ek, entry.title
    if word == exe or word == entry.norm_exe:
        return 100
    if exe.startswith(word):
        return 95
    if word in exe:
        return 90
    if word in entry.alias_words:
        return 88
    if title.startswith(word):
        return 82
    if word in title:
        return 75
    if word in entry.alias or word in entry.cls:
        return 60
    if pinyin and entry.has_han and _pinyin_word(word):
        py = entry.pinyin(word)
        if py is not None:
            return py
    if len(word) < 2:
        return None
    best = None
    for field in entry.fuzzy_candidates:
        score = subsequence_score(word, field)
        if score is not None and (best is None or score > best):
            best = score
            if best == 64.0:
                break
    if best is not None or len(word) < 3:
        return best
    ratio = _typo_ratio(word, entry.typo_tokens)
    return 30 + ratio * 20 if ratio is not None else None


@lru_cache(maxsize=256)
def _search_words(search):
    words = tuple(dict.fromkeys(normalize(search).split()))
    return words, ' '.join(words)


def _rank_entry(entry, words, phrase, pinyin):
    if len(words) == 1:
        score = _score_word(entry, words[0], pinyin)
        return score / 1 if score is not None else None
    scores = []
    for word in words:
        score = _score_word(entry, word, pinyin)
        if score is None:
            return None
        scores.append(score)
    phrase_bonus = 0.35 if phrase in entry.title else 0
    return max(1, sum(scores) / len(words) + phrase_bonus)


def rank(window, search, aliases=ALIASES, names=APP_NAMES, pinyin=True):
    words, phrase = _search_words(search)
    if not words:
        return max(1, 95 - window.order * 0.15)
    return _rank_entry(_search_entry(window, aliases, names), words, phrase, pinyin)


class _SearchIndex:
    def __init__(self, windows, settings):
        self.windows = windows
        self.version = getattr(settings, 'version', None)
        self.aliases = dict(settings.aliases)
        self.names = dict(settings.names)
        self.entries = tuple((w, key_for(w), _search_entry(w, self.aliases, self.names)) for w in windows)
        self.scores = OrderedDict()

    def base_matches(self, words, phrase, pinyin):
        query = words, pinyin
        cached = self.scores.get(query)
        if cached is not None:
            self.scores.move_to_end(query)
            return cached
        matches = []
        for window, key, entry in self.entries:
            score = (_rank_entry(entry, words, phrase, pinyin) if words
                     else max(1, 95 - window.order * 0.15))
            if score is not None:
                matches.append((int(round(score * 100)), window, key, entry.ek))
        self.scores[query] = matches
        if len(self.scores) > 32:
            self.scores.popitem(last=False)
        return matches


def ordered_matches(windows, search, settings, recent, history=None):
    ranks = recent._rank_snapshot() if type(recent) is RecentWindows else recent.ranks()
    matched = []
    if not search:
        for window in windows:
            index = ranks.get((window.pid, window.hwnd))
            value = 100000 - index if index is not None else max(1, 50000 - window.order)
            matched.append((int(value), window))
    else:
        words, phrase = _search_words(search)
        learned = history.scores(search) if history is not None and settings.learn_searches else {}
        windows = tuple(windows)
        index = getattr(settings, '_search_index', None)
        # Public settings maps are mutable, including for callers without a Wox host.
        if (index is None or index.version != getattr(settings, 'version', None) or len(windows) != len(index.windows)
                or any(w is not prev for w, prev in zip(windows, index.windows))
                or index.aliases != settings.aliases or index.names != settings.names):
            index = _SearchIndex(windows, settings)
            if isinstance(settings, Settings):
                settings._search_index = index
        for base, window, key, app in index.base_matches(words, phrase, settings.pinyin_search):
            position = ranks.get(key)
            bonus = max(0, 90 - 6 * position) if position is not None else 0
            habit = min(60, learned.get(app, 0) * 12)
            matched.append((int(base + bonus + habit), window))
    matched.sort(key=lambda item: (-item[0], item[1].order))
    return matched


def window_tails(window, settings, multi_monitor, labels, slot_num=None):
    tails = []
    if slot_num:
        tails.append(ResultTail(type=ResultTailType.TEXT, text=fill_text(labels['slot_tag'], n=slot_num), text_category=ResultTailTextCategory.SUCCESS))
    if getattr(settings, 'show_topmost', True) and window.topmost:
        tails.append(ResultTail(type=ResultTailType.TEXT, text=labels['state_topmost'], text_category=ResultTailTextCategory.WARNING))
    if window.minimized:
        tails.append(ResultTail(type=ResultTailType.TEXT, text=labels['state_minimized']))
    elif window.maximized:
        tails.append(ResultTail(type=ResultTailType.TEXT, text=labels['state_maximized']))
    if window.other_desktop and window.desktop >= 0:
        tails.append(ResultTail(type=ResultTailType.TEXT, text=fill_text(labels['desktop_label'], n=window.desktop + 1)))
    if settings.show_monitor and window.monitor and multi_monitor:
        tails.append(ResultTail(type=ResultTailType.TEXT, text=window.monitor))
    return tails[:3] if len(tails) > 3 else tails


def window_label(window, settings, multi_monitor=False, labels=None):
    lbls = labels or I18N['zh_CN']
    label = display_name(window, settings.names)
    if window.minimized:
        label += ' · ' + lbls['state_minimized']
    elif window.maximized:
        label += ' · ' + lbls['state_maximized']
    if settings.show_monitor and window.monitor and multi_monitor:
        label += ' · ' + window.monitor
    if getattr(settings, 'show_topmost', True) and window.topmost:
        label += ' · ' + lbls['state_topmost']
    if window.other_desktop and window.desktop >= 0:
        label += ' · ' + fill_text(lbls['desktop_label'], n=window.desktop + 1)
    return label


async def wait_focus_release(api, ctx, before, fast=True):
    import asyncio

    hidden = False
    deadline = time.monotonic() + 0.15
    while True:
        if not await api.is_visible(ctx):
            hidden = True
            break
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            break
        await asyncio.sleep(min(0.003, remaining))
    if not fast or not hidden:
        await asyncio.sleep(0.06)
        return
    if not before:
        return
    _ensure_win32_core()
    deadline = time.monotonic() + 0.06
    while time.monotonic() < deadline:
        current = foreground()
        if current and current != before:
            return
        await asyncio.sleep(min(0.003, max(0, deadline - time.monotonic())))


def same_target(hwnd, pid):
    _ensure_win32_core()
    actual = _pid_buffer()
    return bool(is_window(hwnd) and thread_get(hwnd, C.byref(actual)) and actual.value == pid)


def is_active(hwnd):
    _ensure_win32_core()
    current = foreground()
    return bool(current and (current == hwnd or ancestor(current, 3) == hwnd))  # GA_ROOTOWNER


def wait_active(hwnd, seconds=0.12):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        if is_active(hwnd):
            return True
        time.sleep(0.003)
    return is_active(hwnd)


def activate_window(hwnd, pid, labels=None):
    _ensure_win32_actions()
    lbls = labels or I18N['zh_CN']
    if not same_target(hwnd, pid):
        return False, lbls['err_window_gone']
    if iconic(hwnd):
        show_async(hwnd, 9)  # SW_RESTORE; do not restore maximized windows
        deadline = time.monotonic() + 0.45
        while iconic(hwnd) and time.monotonic() < deadline:
            time.sleep(0.004)
    if not same_target(hwnd, pid):
        return False, lbls['err_window_gone']
    if is_active(hwnd):
        return True, 'already active'
    if (set_foreground(hwnd) or is_active(hwnd)) and wait_active(hwnd):
        return True, 'SetForegroundWindow'
    msg = W.MSG()
    peek(C.byref(msg), None, 0, 0, 0)
    me = current_thread()
    for _ in range(3):
        if not same_target(hwnd, pid):
            return False, lbls['err_window_gone']
        current = foreground()
        fg_thread = thread_get(current, None) if current else 0
        target_thread = thread_get(hwnd, None)
        connected = []
        try:
            for tid in dict.fromkeys((fg_thread, target_thread)):
                if tid and tid != me and attach(me, tid, True):
                    connected.append(tid)
            bring_top(hwnd)
            set_foreground(hwnd)
        finally:
            for tid in reversed(connected):
                attach(me, tid, False)
        if wait_active(hwnd):
            return True, 'AttachThreadInput + SetForegroundWindow'
    return False, lbls['err_focus_denied']


def close_window(hwnd, pid, labels=None):
    _ensure_win32_actions()
    lbls = labels or I18N['zh_CN']
    if not same_target(hwnd, pid):
        return False, lbls['err_window_gone']
    if not post_message(hwnd, 0x0010, 0, 0):  # WM_CLOSE
        return False, lbls['err_close_failed']
    return True, 'Close requested'


def refresh_window_state(window):
    if sys.platform != 'win32' or not same_target(window.hwnd, window.pid):
        return window
    try:
        is_min = bool(iconic(window.hwnd))
        is_max = bool(zoomed(window.hwnd))
        is_top = bool(long_get(window.hwnd, -20) & 8)
        return window._with_state(is_min, is_max, is_top)
    except Exception:
        return window


class AppSlots:
    """Persistent app selectors stored via Wox setting API (with legacy JSON migration)."""
    SETTING_KEY = 'app_slots'

    def __init__(self, legacy_path=LEGACY_SLOTS_PATH):
        self.legacy_path = legacy_path
        self.items = {}
        self.error = None
        self._app_to_slot = {}
        self._indexed_items = {}
        self._update_lock = None

    def _parse_json(self, raw):
        data = _json_loads(raw)
        if not isinstance(data, dict):
            raise ValueError('slots must be an object')
        return {
            k: exe_key(v)
            for k, v in data.items()
            if k in '123456789' and len(k) == 1 and isinstance(v, str) and exe_key(v)
        }

    def _reindex(self):
        self._indexed_items = dict(self.items)
        self._app_to_slot = {self.items[slot]: slot for slot in sorted(self.items, reverse=True)}

    def _load_legacy(self):
        try:
            return self._parse_json(_read_text(self.legacy_path, 'utf-8-sig'))
        except FileNotFoundError:
            return None

    async def load_from_api(self, api, ctx):
        import asyncio

        raw = await _optional_rpc(api, 'get_setting', ctx, self.SETTING_KEY, default='')
        if raw:
            try:
                self.items = self._parse_json(raw)
                self._reindex()
                self.error = None
                return
            except (ValueError, TypeError) as exc:
                self.error = str(exc)
        if self.legacy_path:
            try:
                items = await asyncio.to_thread(self._load_legacy)
                if items is not None:
                    self.items = items
                    self._reindex()
                    self.error = None
                    await self._persist_api(api, ctx, items)
            except Exception as exc:
                self.error = str(exc)

    async def _persist_api(self, api, ctx, data):
        encoded = _json_dumps(data)
        if hasattr(api, 'set_setting'):
            await api.set_setting(ctx, SetSettingOption(key=self.SETTING_KEY, value=encoded, platform_specific=True))
        elif hasattr(api, 'save_setting'):
            await api.save_setting(ctx, self.SETTING_KEY, encoded, True)

    async def update(self, slot, app=None, api=None, ctx=None):
        import asyncio

        if slot not in tuple('123456789'):
            raise ValueError('invalid slot')
        if self._update_lock is None:
            self._update_lock = asyncio.Lock()
        async with self._update_lock:
            new = dict(self.items)
            if app:
                new[slot] = exe_key(app)
            else:
                new.pop(slot, None)
            if api is not None and ctx is not None:
                await self._persist_api(api, ctx, new)
            self.items = new
            self._reindex()
            self.error = None

    def slot_for_app(self, app_key):
        if not app_key:
            return None
        if self.items != self._indexed_items:
            self._reindex()
        return self._app_to_slot.get(app_key)

    def resolve(self, slot, windows, recent):
        app = self.items.get(slot)
        if not app:
            return None
        ranks = recent._rank_snapshot() if type(recent) is RecentWindows else recent.ranks()
        matches = [w for w in windows if exe_key(w.exe) == app]
        return min(matches, key=lambda w: (ranks.get((w.pid, w.hwnd), 100000), w.order), default=None)


def slot_command(search):
    parts = normalize(search).split(maxsplit=2)
    if not parts:
        return None
    if re.fullmatch(r'@[1-9]', parts[0]) and len(parts) == 1:
        return 'run', parts[0][1], ''
    if parts == ['slots']:
        return 'list', '', ''
    if len(parts) >= 2 and parts[1] in tuple('123456789'):
        if parts[0] == 'bind':
            return 'bind', parts[1], parts[2] if len(parts) == 3 else ''
        if parts[0] == 'unbind' and len(parts) == 2:
            return 'unbind', parts[1], ''
    return None


class DesktopBridge:
    """Opt-in bridge. Never auto-download or load an unconfigured DLL."""
    def __init__(self, path):
        self.lock = threading.RLock()
        self.dll = None
        self.error = None
        if not path:
            return
        try:
            file = os.path.expandvars(os.path.expanduser(os.fspath(path)))
            if not os.path.isabs(file) or not os.path.isfile(file):
                raise ValueError('desktop_dll must be an existing absolute path')
            _load_ctypes()
            dll = C.CDLL(file, winmode=0x1100)
            for name, args in [('GetWindowDesktopNumber', [W.HWND]), ('IsWindowOnCurrentVirtualDesktop', [W.HWND]), ('GoToDesktopNumber', [C.c_int]), ('GetCurrentDesktopNumber', [])]:
                fn = getattr(dll, name)
                fn.argtypes, fn.restype = args, C.c_int
            if dll.GetCurrentDesktopNumber() < 0:
                raise RuntimeError('desktop bridge is incompatible with this Windows build')
            self.dll = dll
        except Exception as exc:
            self.error = str(exc)

    def current_number(self, blocking=True):
        if self.dll is None or not self.lock.acquire(blocking=blocking):
            return None
        try:
            return self.dll.GetCurrentDesktopNumber()
        finally:
            self.lock.release()

    def info(self, hwnd):
        if self.dll is None:
            return -1, False
        with self.lock:
            current = self.dll.IsWindowOnCurrentVirtualDesktop(hwnd)
            number = self.dll.GetWindowDesktopNumber(hwnd)
            return number, current == 0 and number >= 0

    def go_for(self, window):
        if self.dll is None:
            return not window.other_desktop
        with self.lock:
            if not same_target(window.hwnd, window.pid):
                return False
            current = self.dll.IsWindowOnCurrentVirtualDesktop(window.hwnd)
            if current == 1:
                return True
            number = self.dll.GetWindowDesktopNumber(window.hwnd)
            if current != 0 or number < 0 or self.dll.GoToDesktopNumber(number) < 0:
                return False
            deadline = time.monotonic() + 1.5
            while time.monotonic() < deadline:
                if self.dll.IsWindowOnCurrentVirtualDesktop(window.hwnd) == 1:
                    return True
                time.sleep(.05)
            return False


@lru_cache(maxsize=2048)
def _excluded(exe, title, apps, titles):
    return bool((apps and (apps.match(exe_key(exe)) or apps.match(normalize(exe))))
                or (titles and titles.match(normalize(title))))


def filtered_windows(windows, settings):
    apps = _glob_regex(tuple(settings.exclude_apps))
    titles = _glob_regex(tuple(settings.exclude_titles))
    if not apps and not titles:
        return list(windows)
    return [w for w in windows if not _excluded(w.exe, w.title, apps, titles)]


_FILTERS = frozenset((':min', ':max', ':normal', ':top', ':current', ':other', ':apps', ':all'))
_NUMBERED_FILTER = re.compile(r':[md][1-9][0-9]*')


def parse_filters(search):
    words = None
    if '"' in search or "'" in search:
        import shlex

        try:
            words = shlex.split(search, posix=True)
        except ValueError:
            pass
    if words is None:
        words = search.split()
    filters, terms = set(), []
    for word in words:
        token = normalize(word)
        if token in _FILTERS or _NUMBERED_FILTER.fullmatch(token):
            filters.add(token)
        else:
            terms.append(word)
    return (' '.join(terms) if filters else search), filters


def filter_states(windows, flags, refinements=None):
    refs = refinements or {}
    effective = set(flags)

    state_ref = refs.get('state', 'all')
    if not ({':min', ':max', ':normal', ':top'} & flags) and state_ref in {'min', 'max', 'normal', 'top'}:
        effective.add(':' + state_ref)

    mon_ref = refs.get('monitor', 'all')
    desk_ref = refs.get('desktop', 'all')
    use_mon_ref = mon_ref != 'all' and not any(f.startswith(':m') for f in flags)
    use_desk_ref = desk_ref != 'all' and not any(f in {':current', ':other'} or f.startswith(':d') for f in flags)
    if not (effective - {':apps', ':all'} or use_mon_ref or use_desk_ref):
        return list(windows)

    def keep(w):
        for f in effective:
            if f == ':min' and not w.minimized: return False
            if f == ':max' and (w.minimized or not w.maximized): return False
            if f == ':normal' and (w.minimized or w.maximized): return False
            if f == ':top' and not w.topmost: return False
            if f == ':current' and w.other_desktop: return False
            if f == ':other' and not w.other_desktop: return False
            if f.startswith(':m') and f[2:].isdigit() and normalize(w.monitor) != 'display' + f[2:]: return False
            if f.startswith(':d') and f[2:].isdigit() and w.desktop != int(f[2:]) - 1: return False

        if use_mon_ref:
            if normalize(w.monitor) != mon_ref:
                return False

        if use_desk_ref:
            if desk_ref == 'current' and w.other_desktop:
                return False
            if desk_ref == 'other' and not w.other_desktop:
                return False
            if desk_ref.isdigit() and w.desktop != int(desk_ref):
                return False
        return True

    return [w for w in windows if keep(w)]


def key_for(w):
    return (w.pid, w.hwnd)


def navigation_target(windows, recent, mode, app_search='', settings=None, current=None):
    ranks = recent._rank_snapshot() if type(recent) is RecentWindows else recent.ranks()
    by_key = {key_for(w): w for w in windows}
    ordered = sorted(windows, key=lambda w: (ranks.get(key_for(w), 100000), w.order))
    if not ordered:
        return None
    anchor = by_key.get(current) or next((w for w in ordered if key_for(w) in ranks), ordered[0])
    if mode == 'back':
        return next((w for w in ordered if key_for(w) != key_for(anchor)), None)
    if app_search:
        matches = ordered_matches(windows, app_search, settings, recent)
        if not matches:
            return None
        app = exe_key(matches[0][1].exe)
    else:
        app = exe_key(anchor.exe)
    if not app:
        return None
    group = sorted((w for w in windows if exe_key(w.exe) == app), key=lambda w: (w.pid, w.hwnd))
    if not group:
        return None
    if anchor not in group:
        return next(w for w in ordered if w in group)
    if len(group) < 2:
        return None
    return group[(group.index(anchor) + (-1 if mode == 'prev' else 1)) % len(group)]


def manage_window(window, operation, labels=None):
    _ensure_win32_actions()
    lbls = labels or I18N['zh_CN']
    if not same_target(window.hwnd, window.pid):
        return False, lbls['err_window_gone'], operation
    hwnd = window.hwnd
    if operation == 'top':
        was_top = bool(long_get(hwnd, -20) & 8)
        target = -2 if was_top else -1
        ok = set_pos(hwnd, HWND(target), 0, 0, 0, 0, 0x0013)
        return bool(ok), ('unpin' if was_top else 'pin'), 'top'
    if operation == 'toggle_min':
        op = 'restore' if iconic(hwnd) else 'min'
    else:
        op = operation
    cmd = {'min': 6, 'max': 3, 'restore': 9}[op]
    ok = show_async(hwnd, cmd)
    return bool(ok), op, op


_PREVIEW_LOCK = threading.Lock()


def native_preview(window, stop=None):
    # Native DWM live composition, no captured files, no PrintWindow or screen scraping.
    if not _PREVIEW_LOCK.acquire(timeout=0.6):
        return False, '请先关闭已有预览窗口。'
    hwnd, thumbnail = None, None
    try:
        _ensure_win32_preview()
        if not same_target(window.hwnd, window.pid):
            return False, '窗口已失效。'
        if iconic(window.hwnd) or window.other_desktop:
            return False, '请先恢复窗口并切换到其所在桌面，再预览。'
        hwnd = create_window(0x80 | 8, 'STATIC', 'Window Walker · ' + window.title[:120],
                             0x00C80000, 0x80000000 - 0x100000000, 0, 680, 440,
                             None, None, get_module(None), None)
        if not hwnd:
            return False, '无法创建预览窗口。'
        handle = W.HANDLE()
        if register_thumb(hwnd, window.hwnd, C.byref(handle)) != 0:
            return False, 'DWM 无法预览此窗口。'
        thumbnail = handle
        size, rect = W.SIZE(), W.RECT()
        if thumb_size(handle, C.byref(size)) != 0 or not get_client_rect(hwnd, C.byref(rect)) or min(size.cx, size.cy) <= 0:
            return False, '无法获取预览尺寸。'
        scale = min((rect.right - 16) / size.cx, (rect.bottom - 16) / size.cy)
        width, height = max(1, int(size.cx * scale)), max(1, int(size.cy * scale))
        x, y = (rect.right - width) // 2, (rect.bottom - height) // 2
        props = ThumbProperties(0x1 | 0x4 | 0x8 | 0x10, W.RECT(x, y, x + width, y + height), W.RECT(), 255, True, False)
        if update_thumb(handle, C.byref(props)) != 0:
            return False, '无法显示 DWM 预览。'
        show_async(hwnd, 5)
        set_foreground(hwnd)
        msg = W.MSG()
        while (stop is None or not stop.is_set()) and is_window(hwnd) and same_target(window.hwnd, window.pid):
            while peek(C.byref(msg), hwnd, 0, 0, 1):
                if msg.message == 0x100 and msg.wParam == 27:
                    destroy_window(hwnd)
                    break
                translate_msg(C.byref(msg))
                dispatch_msg(C.byref(msg))
                if not is_window(hwnd):
                    break
            time.sleep(.04)
        return True, '预览已关闭'
    except Exception as exc:
        return False, f'预览失败：{exc}'
    finally:
        if thumbnail:
            unregister_thumb(thumbnail)
        if hwnd and is_window(hwnd):
            destroy_window(hwnd)
        _PREVIEW_LOCK.release()


def build_refinements(windows, multi_monitor, has_desktop, labels):
    total = len(windows)
    min_cnt = max_cnt = top_cnt = other_cnt = 0
    mon_counts, desk_counts = {}, {}
    for w in windows:
        if w.minimized:
            min_cnt += 1
        elif w.maximized:
            max_cnt += 1
        if w.topmost:
            top_cnt += 1
        if multi_monitor and w.monitor:
            key = normalize(w.monitor)
            mon_counts[key] = (w.monitor, mon_counts.get(key, (w.monitor, 0))[1] + 1)
        if has_desktop:
            if w.desktop >= 0:
                desk_counts[w.desktop] = desk_counts.get(w.desktop, 0) + 1
            other_cnt += bool(w.other_desktop)
    normal_cnt = total - min_cnt - max_cnt
    cur_cnt = total - other_cnt

    refs = [
        QueryRefinement(
            id='view',
            title=labels['ref_view'],
            type=QueryRefinementType.SINGLE_SELECT,
            hotkey='ctrl+shift+v',
            default_value=['windows'],
            options=[
                QueryRefinementOption(value='windows', title=labels['view_windows']),
                QueryRefinementOption(value='apps', title=labels['view_apps']),
            ],
        ),
        QueryRefinement(
            id='state',
            title=labels['ref_state'],
            type=QueryRefinementType.SINGLE_SELECT,
            hotkey='ctrl+shift+s',
            default_value=['all'],
            options=[
                QueryRefinementOption(value='all', title=labels['state_all'], count=total),
                QueryRefinementOption(value='normal', title=labels['state_normal'], count=normal_cnt),
                QueryRefinementOption(value='min', title=labels['state_min'], count=min_cnt),
                QueryRefinementOption(value='max', title=labels['state_max'], count=max_cnt),
                QueryRefinementOption(value='top', title=labels['state_top'], count=top_cnt),
            ],
        ),
    ]

    if multi_monitor:
        if len(mon_counts) > 1:
            mon_opts = [QueryRefinementOption(value='all', title=labels['mon_all'], count=total)]
            for key in sorted(mon_counts):
                disp, cnt = mon_counts[key]
                mon_opts.append(QueryRefinementOption(value=key, title=disp, count=cnt))
            refs.append(QueryRefinement(
                id='monitor',
                title=labels['ref_monitor'],
                type=QueryRefinementType.SINGLE_SELECT,
                hotkey='ctrl+shift+m',
                default_value=['all'],
                options=mon_opts,
            ))

    if has_desktop:
        if desk_counts:
            desk_opts = [
                QueryRefinementOption(value='all', title=labels['desk_all'], count=total),
                QueryRefinementOption(value='current', title=labels['desk_current'], count=cur_cnt),
                QueryRefinementOption(value='other', title=labels['desk_other'], count=other_cnt),
            ]
            for dno in sorted(desk_counts):
                desk_opts.append(QueryRefinementOption(
                    value=str(dno),
                    title=fill_text(labels['desktop_label'], n=dno + 1),
                    count=desk_counts[dno],
                ))
            refs.append(QueryRefinement(
                id='desktop',
                title=labels['ref_desktop'],
                type=QueryRefinementType.SINGLE_SELECT,
                hotkey='ctrl+shift+g',
                default_value=['all'],
                options=desk_opts,
            ))

    return refs


_COMMAND_ALIASES = {
        'back': 'back', ':back': 'back', '返回': 'back',
        'next': 'next', ':next': 'next', '下一个': 'next',
        'prev': 'prev', ':prev': 'prev', '上一个': 'prev',
        'preview': 'preview', ':preview': 'preview', '预览': 'preview',
        'slots': 'slots', '槽位': 'slots',
        'bind': 'bind', '绑定': 'bind',
        'unbind': 'unbind', '解绑': 'unbind',
        'status': 'status', ':status': 'status', '状态': 'status',
        'help': 'help', ':help': 'help', '帮助': 'help',
        ':clear-history': 'clear-history',
        ':config': 'config',
    }


class WindowSwitcher(Plugin):
    async def init(self, ctx, params):
        import asyncio

        if hasattr(self, 'cache'):
            await self._on_unload(ctx)
        self.api = params.api
        self.labels = I18N['zh_CN']
        self.settings = Settings()
        self.cache = WindowCache()
        self.recent = RecentWindows()
        self.history = SearchHistory()
        self.slots = AppSlots()
        self._config_error = None
        self._desktop_path = None
        self.desktop = None
        self._action_lock = asyncio.Lock()
        self._visible = {}
        self._preview_stop = None
        self._preview_task = None
        self._preview_thread = None
        self._foreground_task = None
        self._warmup_task = None
        self._monitor = None
        self._history_tail = None
        self._unloading = False

        async def load_settings():
            await self.settings.load_from_api(self.api, ctx)
            await self._load_desktop()

        async def load_history():
            try:
                folder = await _optional_rpc(self.api, 'get_cache_folder', ctx)
                if folder and (path := os.fspath(folder).strip()):
                    await asyncio.to_thread(self.history.load_from_path, os.path.join(path, 'history.json'))
            except Exception:
                pass

        self.labels, *_ = await asyncio.gather(
            self._detect_labels(ctx), load_settings(), load_history(),
            self.slots.load_from_api(self.api, ctx),
            _optional_rpc(self.api, 'on_setting_changed', ctx, self._on_setting_changed),
            _optional_rpc(self.api, 'on_unload', ctx, self._on_unload),
            self._register_tools(ctx),
        )
        if not self._unloading:
            self._warmup_task = asyncio.create_task(self._warmup())

    async def _warmup(self):
        import asyncio

        try:
            if sys.platform == 'win32':
                await asyncio.to_thread(_ensure_win32_core)
                loop = asyncio.get_running_loop()

                def fallback():
                    try:
                        loop.call_soon_threadsafe(self._start_foreground_fallback)
                    except RuntimeError:
                        pass

                self._monitor = WinEventMonitor(self.cache, self.recent, fallback)
                try:
                    self._monitor.start()
                except Exception:
                    self._monitor.stop()
                    self._start_foreground_fallback()
                settings = self.settings
                index = await asyncio.to_thread(self._initial_search_index, self.cache, settings)
                if index.version == settings.version and settings._search_index is None:
                    settings._search_index = index
            elif self.settings.pinyin_search:
                await asyncio.to_thread(pinyin_table)
        except Exception:
            if sys.platform == 'win32' and self._monitor is None:
                self._start_foreground_fallback()

    @staticmethod
    def _initial_search_index(cache, settings):
        rows = cache.snapshot()
        if settings.pinyin_search:
            pinyin_table()
        # Pure scoring entries may be built off-thread. Settings maps are replaced
        # together by the event loop, and the index is checked again before use.
        return _SearchIndex(tuple(filtered_windows(rows, settings)), settings)

    def _start_foreground_fallback(self):
        import asyncio

        if not self._unloading and self._foreground_task is None:
            self._foreground_task = asyncio.create_task(self.watch_foreground())

    def _cancel_bg_tasks(self):
        tasks = []
        for attr in ('_foreground_task', '_warmup_task', '_preview_task'):
            task = getattr(self, attr, None)
            if task is not None and not task.done():
                task.cancel()
                tasks.append(task)
        stop = getattr(self, '_preview_stop', None)
        if stop is not None:
            stop.set()
        monitor = getattr(self, '_monitor', None)
        if monitor is not None:
            monitor.stop()
        return tasks

    async def _on_unload(self, _ctx):
        import asyncio

        self._unloading = True
        tasks = self._cancel_bg_tasks()
        if getattr(self, '_monitor', None) is not None:
            tasks.append(asyncio.to_thread(self._monitor.join))
        preview = getattr(self, '_preview_thread', None)
        if preview is not None:
            tasks.append(asyncio.to_thread(preview.join))
        history = getattr(self, '_history_tail', None)
        if history is not None:
            tasks.append(history)
        if tasks:
            await asyncio.gather(*tasks, return_exceptions=True)
        if hasattr(self, 'cache'):
            self.cache.invalidate()

    async def _load_desktop(self):
        import asyncio

        path = self.settings.desktop_dll
        if path == self._desktop_path:
            return
        self._desktop_path = path
        bridge = await asyncio.to_thread(DesktopBridge, path) if path else None
        if self.settings.desktop_dll == path:
            self.desktop = bridge
            self.cache.desktop = bridge if bridge and bridge.dll else None
            self.cache.invalidate()

    async def _on_setting_changed(self, _ctx, key, value):
        self.settings.apply_setting(key, value)
        if key == 'desktop_dll':
            await self._load_desktop()

    async def _windows(self):
        rows = self.cache.fast_snapshot()
        if rows is not None:
            return rows
        import asyncio

        return await asyncio.to_thread(self.cache.snapshot)

    async def _detect_labels(self, ctx):
        if hasattr(self.api, 'get_translation'):
            try:
                code = (await self.api.get_translation(ctx, 'lang_code') or '').strip()
                if code in I18N:
                    return I18N[code]
            except Exception:
                pass
        return I18N['zh_CN']

    async def toast(self, ctx, message):
        if hasattr(self.api, 'show_toast_msg'):
            try:
                res = await self.api.show_toast_msg(ctx, ShowToastMsgOption(title='Window Walker', message=message))
                if getattr(res, 'success', False):
                    return
            except Exception:
                pass
        if hasattr(self.api, 'notify'):
            try:
                await self.api.notify(ctx, message)
            except Exception:
                pass

    async def _register_tools(self, ctx):
        import asyncio

        if not hasattr(self.api, 'register_plugin_tool'):
            return

        async def _find_window(hwnd_val, pid_val=None):
            hwnd_int = int(hwnd_val)
            for w in filtered_windows(await self._windows(), self.settings):
                if w.hwnd == hwnd_int and (pid_val is None or w.pid == int(pid_val)):
                    return w
            return None

        async def handle_list_windows(_tool_ctx, option):
            args = option.arguments or {}
            keyword = str(args.get('keyword') or '').strip()
            state = str(args.get('state') or 'all').strip().lower()
            windows = filtered_windows(await self._windows(), self.settings)
            if state != 'all':
                windows = filter_states(windows, {':' + state})
            matched = ordered_matches(windows, keyword, self.settings, self.recent, self.history)
            return InvokePluginToolHandlerResult(output={
                'windows': [
                    {
                        'hwnd': w.hwnd,
                        'pid': w.pid,
                        'title': w.title,
                        'app': display_name(w, self.settings.names),
                        'exe': w.exe,
                        'path': w.path,
                        'minimized': w.minimized,
                        'maximized': w.maximized,
                        'topmost': w.topmost,
                        'monitor': w.monitor,
                        'desktop': w.desktop,
                    }
                    for _, w in matched
                ]
            })

        async def handle_activate_window(tool_ctx, option):
            args = option.arguments or {}
            hwnd_val = args.get('hwnd')
            pid_val = args.get('pid')
            win = await _find_window(hwnd_val, pid_val)
            if win is None:
                return InvokePluginToolHandlerResult(error=PluginToolError(code='WINDOW_NOT_FOUND', message=self.labels['err_window_gone']))
            before = _foreground_hwnd()
            await self.api.hide_app(tool_ctx)
            await wait_focus_release(self.api, tool_ctx, before, self.settings.fast_switch)
            async with self._action_lock:
                if self.desktop is not None and self.desktop.dll is not None and not await asyncio.to_thread(self.desktop.go_for, win):
                    return InvokePluginToolHandlerResult(error=PluginToolError(code='DESKTOP_SWITCH_FAILED', message=self.labels['err_desktop_switch']))
                ok, detail = await asyncio.to_thread(activate_window, win.hwnd, win.pid, self.labels)
            if not ok:
                return InvokePluginToolHandlerResult(error=PluginToolError(code='EXECUTION_FAILED', message=detail))
            self.recent.touch((win.pid, win.hwnd))
            self.cache.invalidate()
            return InvokePluginToolHandlerResult(output={'hwnd': win.hwnd, 'pid': win.pid, 'title': win.title, 'activated': True})

        async def handle_manage_window(_tool_ctx, option):
            args = option.arguments or {}
            hwnd_val = args.get('hwnd')
            op = str(args.get('operation') or '')
            pid_val = args.get('pid')
            win = await _find_window(hwnd_val, pid_val)
            if win is None:
                return InvokePluginToolHandlerResult(error=PluginToolError(code='WINDOW_NOT_FOUND', message=self.labels['err_window_gone']))
            async with self._action_lock:
                ok, detail, _ = await asyncio.to_thread(manage_window, win, op, self.labels)
            self.cache.invalidate()
            if not ok:
                return InvokePluginToolHandlerResult(error=PluginToolError(code='EXECUTION_FAILED', message=str(detail)))
            return InvokePluginToolHandlerResult(output={'hwnd': win.hwnd, 'operation': op, 'ok': True})

        async def handle_close_window(_tool_ctx, option):
            args = option.arguments or {}
            hwnd_val = args.get('hwnd')
            pid_val = args.get('pid')
            win = await _find_window(hwnd_val, pid_val)
            if win is None:
                return InvokePluginToolHandlerResult(error=PluginToolError(code='WINDOW_NOT_FOUND', message=self.labels['err_window_gone']))
            ok, detail = await asyncio.to_thread(close_window, win.hwnd, win.pid, self.labels)
            self.cache.invalidate()
            if not ok:
                return InvokePluginToolHandlerResult(error=PluginToolError(code='EXECUTION_FAILED', message=detail))
            return InvokePluginToolHandlerResult(output={'hwnd': win.hwnd, 'requested': True})

        tools = [
            (
                PluginToolDescriptor(
                    name='list_windows',
                    description='i18n:tool_list_windows',
                    input_schema={
                        'type': 'object',
                        'properties': {
                            'keyword': {'type': 'string', 'maxLength': 200},
                            'state': {'type': 'string', 'enum': ['all', 'normal', 'min', 'max', 'top']},
                        },
                        'additionalProperties': False,
                    },
                    output_schema={
                        'type': 'object',
                        'properties': {'windows': {'type': 'array', 'items': {'type': 'object'}}},
                        'required': ['windows'],
                    },
                    annotations=PluginToolAnnotations(read_only=True, destructive=False, idempotent=True, requires_ui=False),
                ),
                handle_list_windows,
            ),
            (
                PluginToolDescriptor(
                    name='activate_window',
                    description='i18n:tool_activate_window',
                    input_schema={
                        'type': 'object',
                        'properties': {'hwnd': {'type': 'integer', 'minimum': 1}, 'pid': {'type': 'integer', 'minimum': 1}},
                        'required': ['hwnd'],
                        'additionalProperties': False,
                    },
                    output_schema={
                        'type': 'object',
                        'properties': {'hwnd': {'type': 'integer'}, 'pid': {'type': 'integer'}, 'title': {'type': 'string'}, 'activated': {'type': 'boolean'}},
                        'required': ['hwnd', 'pid', 'title', 'activated'],
                    },
                    annotations=PluginToolAnnotations(read_only=False, destructive=False, idempotent=True, requires_ui=True),
                ),
                handle_activate_window,
            ),
            (
                PluginToolDescriptor(
                    name='manage_window',
                    description='i18n:tool_manage_window',
                    input_schema={
                        'type': 'object',
                        'properties': {
                            'hwnd': {'type': 'integer', 'minimum': 1},
                            'pid': {'type': 'integer', 'minimum': 1},
                            'operation': {'type': 'string', 'enum': ['min', 'max', 'restore', 'top']},
                        },
                        'required': ['hwnd', 'operation'],
                        'additionalProperties': False,
                    },
                    output_schema={
                        'type': 'object',
                        'properties': {'hwnd': {'type': 'integer'}, 'operation': {'type': 'string'}, 'ok': {'type': 'boolean'}},
                        'required': ['hwnd', 'operation', 'ok'],
                    },
                    annotations=PluginToolAnnotations(read_only=False, destructive=False, idempotent=False, requires_ui=True),
                ),
                handle_manage_window,
            ),
            (
                PluginToolDescriptor(
                    name='close_window',
                    description='i18n:tool_close_window',
                    input_schema={
                        'type': 'object',
                        'properties': {'hwnd': {'type': 'integer', 'minimum': 1}, 'pid': {'type': 'integer', 'minimum': 1}},
                        'required': ['hwnd'],
                        'additionalProperties': False,
                    },
                    output_schema={
                        'type': 'object',
                        'properties': {'hwnd': {'type': 'integer'}, 'requested': {'type': 'boolean'}},
                        'required': ['hwnd', 'requested'],
                    },
                    annotations=PluginToolAnnotations(read_only=False, destructive=True, idempotent=False, requires_ui=True),
                ),
                handle_close_window,
            ),
        ]
        async def register(desc, handler):
            try:
                await self.api.register_plugin_tool(ctx, RegisterPluginToolOption(tool=desc, handler=handler))
            except Exception as exc:
                await _optional_rpc(self.api, 'log', ctx, LogLevel.WARNING, f'Window Walker tool {desc.name}: {exc}')

        await asyncio.gather(*(register(desc, handler) for desc, handler in tools))

    async def watch_foreground(self):
        import asyncio

        last_raw = None
        own_pid = os.getpid()
        while True:
            try:
                _ensure_win32_core()
                raw = foreground()
                if raw and raw != last_raw:
                    last_raw = raw
                    key = _key_for_hwnd(raw)
                    if key is not None and not await asyncio.to_thread(_ignore_foreground, key, self.cache.path_for, own_pid):
                        self.recent.touch(key)
                        self.cache.invalidate()
            except Exception:
                pass
            await asyncio.sleep(FOREGROUND_INTERVAL)

    async def _record_history(self, ctx, search, exe, previous):
        import asyncio

        if previous is not None:
            await previous
        history = self.history
        try:
            await asyncio.to_thread(history.record, search, exe)
        except Exception as exc:
            await _optional_rpc(self.api, 'log', ctx, LogLevel.ERROR, f'Window Walker history: {exc!r}')
        else:
            if history.error:
                await _optional_rpc(self.api, 'log', ctx, LogLevel.ERROR, 'Window Walker history: ' + history.error)

    def action_for(self, window, search):
        async def run(ctx, _action_context):
            import asyncio

            try:
                before = _foreground_hwnd()
                await self.api.hide_app(ctx)
                await wait_focus_release(self.api, ctx, before, self.settings.fast_switch)
                async with self._action_lock:
                    if self.desktop is not None and self.desktop.dll is not None and not await asyncio.to_thread(self.desktop.go_for, window):
                        ok, detail = False, self.labels['err_desktop_switch']
                    elif window.other_desktop and (self.desktop is None or self.desktop.dll is None):
                        ok, detail = False, self.labels['err_no_desktop_bridge']
                    else:
                        ok, detail = await asyncio.to_thread(activate_window, window.hwnd, window.pid, self.labels)
                if not ok:
                    await self.api.log(ctx, LogLevel.ERROR, 'Window activation failed: ' + detail)
                    await self.toast(ctx, detail)
                else:
                    self.recent.touch((window.pid, window.hwnd))
                    if self.settings.learn_searches and search.strip():
                        self._history_tail = asyncio.create_task(
                            self._record_history(ctx, search, window.exe, self._history_tail)
                        )
                self.cache.invalidate()
            except Exception as exc:
                await self.api.log(ctx, LogLevel.ERROR, f'Window Switcher: {exc!r}')
                await self.toast(ctx, self.labels['toast_switch_err'])
        return run

    def close_action_for(self, window, result_id):
        async def run(ctx, _action_context):
            import asyncio

            try:
                ok, detail = await asyncio.to_thread(close_window, window.hwnd, window.pid, self.labels)
                if not ok:
                    await self.toast(ctx, detail)
                    return

                closed = False
                deadline = time.monotonic() + 0.25
                while True:
                    if not same_target(window.hwnd, window.pid):
                        closed = True
                        break
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        break
                    await asyncio.sleep(min(0.01, remaining))

                self.cache.invalidate()
                if closed:
                    self.recent.forget(key_for(window))
                    self._visible.pop(result_id, None)
                    removed = False
                    if hasattr(self.api, 'remove_result'):
                        try:
                            res = await self.api.remove_result(ctx, RemoveResultOption(result_id=result_id))
                            removed = bool(getattr(res, 'success', False))
                        except Exception:
                            removed = False
                    if not removed and hasattr(self.api, 'refresh_query'):
                        await self.api.refresh_query(ctx, RefreshQueryParam(preserve_selected_index=True))
                    await self.toast(ctx, fill_text(self.labels['toast_closed'], title=window.title))
                else:
                    # Window remained open (likely save/confirmation prompt); hand focus over so user can reply.
                    before = _foreground_hwnd()
                    await self.api.hide_app(ctx)
                    await wait_focus_release(self.api, ctx, before, self.settings.fast_switch)
                    async with self._action_lock:
                        await asyncio.to_thread(activate_window, window.hwnd, window.pid, self.labels)
            except Exception as exc:
                await self.api.log(ctx, LogLevel.ERROR, f'Window Walker close: {exc!r}')
                await self.toast(ctx, self.labels['toast_close_err'])
        return run

    def slot_update_action(self, slot, app=None):
        async def run(ctx, _action_context):
            try:
                await self.slots.update(slot, app, api=self.api, ctx=ctx)
                message = (
                    fill_text(self.labels['toast_slot_bound'], slot=slot, app=self.settings.names.get(app, app))
                    if app else fill_text(self.labels['toast_slot_unbound'], slot=slot)
                )
                await self.toast(ctx, message)
            except Exception as exc:
                await self.api.log(ctx, LogLevel.ERROR, f'Window Walker slots: {exc}')
                await self.toast(ctx, self.labels['toast_slot_save_err'])
        return run

    def slot_results(self, command, windows, multi_monitor):
        mode, slot, search = command
        labels = self.labels
        if mode in ('run', 'list'):
            results = []
            keys = [slot] if mode == 'run' else sorted(self.slots.items)
            for key in keys:
                app = self.slots.items.get(key)
                window = self.slots.resolve(key, windows, self.recent)
                if window is None:
                    txt = labels['slot_empty_app'] if app else fill_text(labels['slot_empty_tip'], slot=key)
                    app_disp = self.settings.names.get(app, app) if app else '?'
                    results.append(Result(title=f'@{key} · {app_disp}', sub_title=txt, icon=WINDOW_ICON, score=0, actions=[]))
                    continue
                results.append(Result(
                    id=f'slot:{key}:{window.pid}:{window.hwnd}',
                    title=f'@{key} · {window.title}',
                    sub_title=display_name(window, self.settings.names),
                    tails=window_tails(window, self.settings, multi_monitor, labels),
                    icon=window_icon(window),
                    score=10000 - int(key),
                    identity_key='slot:' + key,
                    actions=[ResultAction(name=labels['slot_switch_act'], icon=ICON_SWITCH, is_default=True,
                                          prevent_hide_after_action=True, action=self.action_for(window, ''))],
                ))
            return results or [Result(title=labels['slot_none_title'], sub_title=labels['slot_none_sub'], icon=WINDOW_ICON, score=0, actions=[])]
        if mode == 'unbind':
            app = self.slots.items.get(slot)
            if not app:
                return [Result(title=fill_text(labels['slot_unbound'], slot=slot), icon=WINDOW_ICON, score=0, actions=[])]
            return [Result(
                title=fill_text(labels['slot_unbind_title'], slot=slot, app=self.settings.names.get(app, app)),
                sub_title=labels['slot_unbind_sub'],
                icon=WINDOW_ICON,
                score=10000,
                actions=[ResultAction(name=labels['slot_unbind_act'], icon=ICON_CLOSE, is_default=True, action=self.slot_update_action(slot))],
            )]
        results, seen = [], set()
        for score, window in ordered_matches(windows, search, self.settings, self.recent, self.history):
            app = exe_key(window.exe)
            if not app or app in seen:
                continue
            seen.add(app)
            current = self.slots.items.get(slot)
            suffix = fill_text(labels['slot_bind_override'], app=self.settings.names.get(current, current)) if current and current != app else ''
            results.append(Result(
                title=fill_text(labels['slot_bind_title'], slot=slot, app=display_name(window, self.settings.names)),
                sub_title=window.title + suffix,
                icon=window_icon(window),
                score=score,
                actions=[ResultAction(name=labels['slot_bind_act'], icon=ICON_EDIT, is_default=True,
                                      action=self.slot_update_action(slot, app))],
            ))
        return results or [Result(title=labels['slot_no_apps'], sub_title=labels['slot_no_apps_sub'], icon=WINDOW_ICON, score=0, actions=[])]

    def manage_action(self, window, operation, result_id, multi_monitor):
        async def run(ctx, _action_context):
            import asyncio

            try:
                cur_win = self._visible.get(result_id, window)
                async with self._action_lock:
                    ok, outcome, _ = await asyncio.to_thread(manage_window, cur_win, operation, self.labels)
                if not ok:
                    await self.toast(ctx, str(outcome))
                    return
                await asyncio.sleep(0.05)
                updated = await asyncio.to_thread(refresh_window_state, cur_win)
                self._visible[result_id] = updated
                self.cache.invalidate()
                slot_num = self.slots.slot_for_app(exe_key(updated.exe))
                if hasattr(self.api, 'update_result'):
                    await self.api.update_result(ctx, UpdatableResult(
                        id=result_id,
                        tails=window_tails(updated, self.settings, multi_monitor, self.labels, slot_num=slot_num),
                    ))
                msg_key = {
                    'pin': 'toast_pinned',
                    'unpin': 'toast_unpinned',
                    'min': 'toast_minimized',
                    'max': 'toast_maximized',
                    'restore': 'toast_restored',
                }.get(outcome, 'toast_restored')
                await self.toast(ctx, fill_text(self.labels[msg_key], title=updated.title))
            except Exception as exc:
                await self.api.log(ctx, LogLevel.ERROR, f'Window Walker operation: {exc!r}')
                await self.toast(ctx, self.labels['toast_op_err'])
        return run

    def copy_title_action(self, window):
        async def run(ctx, _action_context):
            try:
                await self.api.copy(ctx, CopyParams(type=CopyType.TEXT, text=window.title))
                await self.toast(ctx, fill_text(self.labels['toast_copied_title'], title=window.title))
            except Exception as exc:
                await self.api.log(ctx, LogLevel.ERROR, f'Window Walker copy: {exc!r}')
        return run

    def open_folder_action(self, window):
        async def run(ctx, _action_context):
            import asyncio

            if not window.path:
                return
            try:
                await asyncio.to_thread(os.startfile, os.path.dirname(os.fspath(window.path)) or '.')
            except Exception as exc:
                await self.toast(ctx, str(exc))
        return run

    def preview_action(self, window):
        async def run(ctx, _action_context):
            import asyncio

            if self._preview_task and not self._preview_task.done():
                if self._preview_stop is not None:
                    self._preview_stop.set()
                try:
                    await asyncio.wait_for(self._preview_task, timeout=0.6)
                except asyncio.TimeoutError:
                    await self.toast(ctx, self.labels['toast_preview_busy'])
                    return
                except Exception:
                    pass
            before = _foreground_hwnd()
            await self.api.hide_app(ctx)
            await wait_focus_release(self.api, ctx, before, self.settings.fast_switch)

            async def show():
                loop = asyncio.get_running_loop()
                future = loop.create_future()
                stop = threading.Event()
                self._preview_stop = stop

                def complete(value):
                    if not future.done():
                        future.set_result(value)

                def worker():
                    value = native_preview(window, stop)
                    try:
                        loop.call_soon_threadsafe(complete, value)
                    except RuntimeError:
                        pass

                self._preview_thread = threading.Thread(target=worker, name='WindowWalkerPreview', daemon=True)
                self._preview_thread.start()
                try:
                    ok, detail = await future
                    if not ok:
                        await self.toast(ctx, detail)
                finally:
                    stop.set()

            self._preview_task = asyncio.create_task(show())
        return run

    def clear_history_action(self):
        async def run(ctx, _action_context):
            import asyncio

            previous = self._history_tail

            async def clear():
                if previous is not None:
                    await previous
                try:
                    await asyncio.to_thread(self.history.clear)
                except OSError as exc:
                    await self.toast(ctx, str(exc))
                else:
                    await self.toast(ctx, self.labels['toast_history_cleared'])

            self._history_tail = asyncio.create_task(clear())
            await asyncio.shield(self._history_tail)
        return run

    def window_result(self, window, score, search, multi_monitor=False, title=None, sub_title=None):
        identity_key = f'{window.pid}:{window.hwnd}'
        result_id = 'win:' + identity_key
        self._visible[result_id] = window
        labels = self.labels
        settings = self.settings
        ek = exe_key(window.exe)
        slot_num = self.slots.slot_for_app(ek)
        actions = [
            ResultAction(name=labels['act_switch'], icon=ICON_SWITCH, is_default=True, prevent_hide_after_action=True, action=self.action_for(window, search)),
            ResultAction(name=labels['act_preview'], icon=ICON_PREVIEW, hotkey='ctrl+enter', prevent_hide_after_action=True, action=self.preview_action(window)),
            ResultAction(name=labels['act_unpin'] if window.topmost else labels['act_pin'], icon=ICON_PIN, hotkey='ctrl+t', prevent_hide_after_action=True, action=self.manage_action(window, 'top', result_id, multi_monitor)),
            ResultAction(name=labels['act_restore'] if window.minimized else labels['act_min'], icon=ICON_RESTORE if window.minimized else ICON_MINIMIZE, hotkey='ctrl+m', prevent_hide_after_action=True, action=self.manage_action(window, 'toggle_min', result_id, multi_monitor)),
            ResultAction(name=labels['act_max'], icon=ICON_MAXIMIZE, prevent_hide_after_action=True, action=self.manage_action(window, 'max', result_id, multi_monitor)),
            ResultAction(name=labels['act_copy_title'], icon=ICON_COPY, hotkey='ctrl+l', action=self.copy_title_action(window)),
        ]
        if window.path:
            actions.append(ResultAction(name=labels['act_open_folder'], icon=ICON_FOLDER, action=self.open_folder_action(window)))
        actions.append(
            ResultAction(name=labels['act_close'], icon=ICON_CLOSE, hotkey='ctrl+q', prevent_hide_after_action=True, action=self.close_action_for(window, result_id))
        )
        return Result(
            id=result_id,
            title=title or window.title,
            sub_title=sub_title or settings.names.get(ek, window.exe or window.cls or 'Windows'),
            tails=window_tails(window, settings, multi_monitor, labels, slot_num=slot_num),
            icon=window_icon(window),
            score=int(score),
            identity_key=identity_key,
            actions=actions,
        )

    def _extract_command_and_tail(self, query, search):
        raw_cmd = normalize(getattr(query, 'command', '') or '')
        hint = getattr(query, 'query_hint', None)
        hint_map = {}
        if hint and getattr(hint, 'elements', None):
            for el in hint.elements:
                if getattr(el, 'id', ''):
                    hint_map[el.id] = (getattr(el, 'value', '') or '').strip()

        canonical = _COMMAND_ALIASES.get(raw_cmd)
        if canonical:
            if canonical in ('next', 'prev') and 'app' in hint_map:
                return canonical, hint_map['app']
            if canonical == 'preview' and 'query' in hint_map:
                return canonical, hint_map['query']
            if canonical in ('bind', 'unbind') and 'slot' in hint_map:
                return canonical, hint_map['slot']
            return canonical, search

        parts = normalize(search).split(maxsplit=1)
        if not parts:
            return None, ''
        canonical = _COMMAND_ALIASES.get(parts[0])
        if canonical:
            raw_parts = search.split(maxsplit=1)
            return canonical, raw_parts[1].strip() if len(raw_parts) > 1 else ''
        return None, search

    def command_results(self, cmd, tail, windows, multi_monitor):
        labels = self.labels
        def info(title, subtitle='', actions=None):
            return Result(title=title, sub_title=subtitle, icon=WINDOW_ICON, score=10000, actions=actions or [])
        if cmd in ('back', 'next', 'prev'):
            target = navigation_target(windows, self.recent, cmd, tail, self.settings, foreground_key())
            if target is None:
                return [info(labels['err_no_nav'], labels['err_no_nav_sub'])]
            return [self.window_result(target, 100000, '', multi_monitor=multi_monitor, title=target.title)]
        if cmd == 'preview':
            matched = ordered_matches(windows, tail, self.settings, self.recent, self.history)
            return [
                Result(
                    id=f'preview:{w.pid}:{w.hwnd}',
                    title=w.title,
                    sub_title=fill_text(labels['preview_row_sub'], label=display_name(w, self.settings.names)),
                    tails=window_tails(w, self.settings, multi_monitor, labels),
                    icon=window_icon(w),
                    score=score,
                    identity_key=f'preview:{w.pid}:{w.hwnd}',
                    actions=[ResultAction(name=labels['preview_row_act'], icon=ICON_PREVIEW, is_default=True,
                                          prevent_hide_after_action=True, action=self.preview_action(w))],
                )
                for score, w in matched
            ] or [info(labels['err_no_preview'])]
        if cmd == 'clear-history':
            return [info(labels['clear_hist_title'], labels['clear_hist_sub'],
                         [ResultAction(name=labels['clear_hist_act'], icon=ICON_CLOSE, is_default=True, action=self.clear_history_action())])]
        if cmd == 'status':
            return [
                info(labels['status_ver'], fill_text(labels['status_counts'], w=len(windows), s=len(self.slots.items))),
                info(labels['status_uwp'], labels['status_uwp_on']),
                info(labels['status_desktop'], (self.desktop.error or labels['status_desktop_on']) if self.desktop else labels['status_desktop_off']),
                info(labels['status_hist'], self.history.error or fill_text(labels['status_hist_val'], n=len(self.history.items))),
            ]
        if cmd == 'help':
            return [
                info(labels['help_1_t'], labels['help_1_s']),
                info(labels['help_2_t'], labels['help_2_s']),
                info(labels['help_3_t'], labels['help_3_s']),
                info(labels['help_4_t'], labels['help_4_s']),
                info(labels['help_5_t'], labels['help_5_s']),
            ]
        return None

    async def query(self, ctx, query):
        if sys.platform != 'win32':
            return QueryResponse(results=[])
        search = (query.search or '').strip()
        self.settings.refresh()
        if self.settings.error != self._config_error:
            self._config_error = self.settings.error
            if self._config_error:
                await self.api.log(ctx, LogLevel.ERROR, 'Window Walker config: ' + self._config_error)
        if self.settings.desktop_dll != self._desktop_path:
            await self._load_desktop()

        windows = await self._windows()
        multi_monitor = self.cache.multi_monitor
        term, flags = parse_filters(search)
        apply_exclusions = ':all' not in flags and (self.settings.exclude_apps or self.settings.exclude_titles)
        current = foreground_key()
        if current is not None:
            # The snapshot's lookup table is reused. Check the filter only for the foreground row.
            active = self.cache.window_for_key(current)
            if active is not None:
                if not (0 <= active.order < len(windows) and windows[active.order] is active):
                    active = next((w for w in windows if key_for(w) == current), None)
                if active is not None and (not apply_exclusions or filtered_windows((active,), self.settings)):
                    self.recent.touch(current)
        if apply_exclusions:
            windows = filtered_windows(windows, self.settings)

        self._visible.clear()

        cmd, tail = self._extract_command_and_tail(query, search)
        if cmd in ('slots', 'bind', 'unbind'):
            slot_cmd_tuple = ('list', '', '') if cmd == 'slots' else slot_command(f'{cmd} {tail}'.strip())
            if slot_cmd_tuple is not None:
                return QueryResponse(results=self.slot_results(slot_cmd_tuple, windows, multi_monitor))
        elif cmd == 'config':
            return QueryResponse(results=self.command_results('help', '', windows, multi_monitor))
        elif cmd is not None:
            res = self.command_results(cmd, tail, windows, multi_monitor)
            if res is not None:
                return QueryResponse(results=res)

        slot_cmd = slot_command(search)
        if slot_cmd is not None:
            return QueryResponse(results=self.slot_results(slot_cmd, windows, multi_monitor))

        refs = getattr(query, 'refinements', None) or {}
        has_desktop = self.desktop is not None and self.desktop.dll is not None
        refinements = build_refinements(windows, multi_monitor, has_desktop, self.labels)
        filtered = filter_states(windows, flags, refs)

        group_by_app = (':apps' in flags) or (refs.get('view') == 'apps')
        matched = ordered_matches(filtered, term, self.settings, self.recent, self.history)
        if group_by_app:
            results = []
            counts = {}
            best = {}
            for score, w in matched:
                app = exe_key(w.exe) or f'pid:{w.pid}'
                count = counts.get(app, 0)
                counts[app] = count + 1
                if not count:
                    best[app] = score, w
            for app, (score, w) in best.items():
                results.append(self.window_result(
                    w, score, term, multi_monitor=multi_monitor,
                    title=display_name(w, self.settings.names),
                    sub_title=fill_text(self.labels['grouped_sub'], n=counts[app], title=w.title),
                ))
        else:
            results = [self.window_result(w, score, term, multi_monitor=multi_monitor) for score, w in matched]
        if not results:
            results.append(Result(title=self.labels['empty_title'], sub_title=self.labels['empty_sub'], icon=WINDOW_ICON, score=0, actions=[]))
        return QueryResponse(results=results, refinements=refinements)


plugin = WindowSwitcher()
