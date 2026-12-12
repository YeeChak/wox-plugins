# {
#   "Id": "8c4f1d2e-7b6a-4e91-a3c5-9d8e2f10b4a7",
#   "Name": "i18n:plugin_name",
#   "Author": "YeeChak",
#   "Version": "2.1.0",
#   "MinWoxVersion": "2.4.5",
#   "Runtime": "PYTHON",
#   "Description": "i18n:plugin_description",
#   "Website": "https://docs.liquid.ai",
#   "Icon": "svg:<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 48 48\"><defs><linearGradient id=\"r\" x2=\"1\" y2=\"1\"><stop stop-color=\"#4338ca\"/><stop offset=\"1\" stop-color=\"#0f766e\"/></linearGradient></defs><rect width=\"48\" height=\"48\" rx=\"11\" fill=\"url(#r)\"/><path d=\"M12 24h10c6 0 6-12 14-12M22 24c6 0 6 12 14 12M22 24h14\" fill=\"none\" stroke=\"#e0f2fe\" stroke-width=\"2.5\"/><circle cx=\"12\" cy=\"24\" r=\"4\" fill=\"#fff\"/><circle cx=\"36\" cy=\"12\" r=\"3.5\" fill=\"#a7f3d0\"/><circle cx=\"36\" cy=\"24\" r=\"3.5\" fill=\"#fff\"/><circle cx=\"36\" cy=\"36\" r=\"3.5\" fill=\"#a7f3d0\"/></svg>",
#   "TriggerKeywords": [
#     "*",
#     "dr",
#     "ask"
#   ],
#   "SupportedOS": [
#     "Windows",
#     "Darwin",
#     "Linux"
#   ],
#   "Features": [
#     {
#       "Name": "debounce",
#       "Params": {
#         "IntervalMs": 350
#       }
#     },
#     {
#       "Name": "ignoreAutoScore"
#     },
#     {
#       "Name": "queryEnv",
#       "Params": {
#         "requireActiveWindowName": "true",
#         "requireActiveWindowPid": "true",
#         "requireActiveBrowserUrl": "true"
#       }
#     },
#     {
#       "Name": "querySelection"
#     }
#   ],
#   "Commands": [
#     {
#       "Command": "plugins",
#       "Aliases": [
#         "list",
#         "插件"
#       ],
#       "Description": "i18n:cmd_plugins",
#       "DebounceMs": 0
#     },
#     {
#       "Command": "refresh",
#       "Aliases": [
#         "reload",
#         "刷新"
#       ],
#       "Description": "i18n:cmd_refresh",
#       "DebounceMs": 0
#     },
#     {
#       "Command": "status",
#       "Aliases": [
#         "状态"
#       ],
#       "Description": "i18n:cmd_status",
#       "DebounceMs": 0
#     },
#     {
#       "Command": "clear",
#       "Aliases": [
#         "清除缓存"
#       ],
#       "Description": "i18n:cmd_clear",
#       "DebounceMs": 0
#     },
#     {
#       "Command": "prefs",
#       "Aliases": [
#         "preferences",
#         "偏好"
#       ],
#       "Description": "i18n:cmd_prefs",
#       "DebounceMs": 0
#     }
#   ],
#   "SettingDefinitions": [
#     {
#       "Type": "head",
#       "Value": {
#         "Content": "i18n:head_engine",
#         "Tooltip": "i18n:head_engine_tip"
#       }
#     },
#     {
#       "Type": "select",
#       "Value": {
#         "Key": "routing_mode",
#         "Label": "i18n:set_routing_mode",
#         "DefaultValue": "dual_fast",
#         "Tooltip": "i18n:set_routing_mode_tip",
#         "Options": [
#           {
#             "Label": "i18n:opt_mode_dual_fast",
#             "Value": "dual_fast"
#           },
#           {
#             "Label": "i18n:opt_mode_dual_ensemble",
#             "Value": "dual_ensemble"
#           },
#           {
#             "Label": "i18n:opt_mode_subq",
#             "Value": "subq"
#           },
#           {
#             "Label": "i18n:opt_mode_liquid",
#             "Value": "liquid"
#           }
#         ]
#       }
#     },
#     {
#       "Type": "password",
#       "Value": {
#         "Key": "subq_api_key",
#         "Label": "i18n:set_subq_api_key",
#         "DefaultValue": "",
#         "Tooltip": "i18n:set_subq_api_key_tip",
#         "MaxLines": 1
#       }
#     },
#     {
#       "Type": "password",
#       "Value": {
#         "Key": "api_key",
#         "Label": "i18n:set_api_key",
#         "DefaultValue": "",
#         "Tooltip": "i18n:set_api_key_tip",
#         "MaxLines": 1
#       }
#     },
#     {
#       "Type": "head",
#       "Value": {
#         "Content": "i18n:head_smart",
#         "Tooltip": "i18n:head_smart_tip"
#       }
#     },
#     {
#       "Type": "checkbox",
#       "Value": {
#         "Key": "global_routing",
#         "Label": "i18n:set_global_routing",
#         "DefaultValue": "true",
#         "Tooltip": "i18n:set_global_routing_tip"
#       }
#     },
#     {
#       "Type": "checkbox",
#       "Value": {
#         "Key": "context_awareness",
#         "Label": "i18n:set_context_awareness",
#         "DefaultValue": "true",
#         "Tooltip": "i18n:set_context_awareness_tip"
#       }
#     },
#     {
#       "Type": "checkbox",
#       "Value": {
#         "Key": "share_context",
#         "Label": "i18n:set_share_context",
#         "DefaultValue": "false",
#         "Tooltip": "i18n:set_share_context_tip"
#       }
#     },
#     {
#       "Type": "checkbox",
#       "Value": {
#         "Key": "semantic_rerank",
#         "Label": "i18n:set_semantic_rerank",
#         "DefaultValue": "true",
#         "Tooltip": "i18n:set_semantic_rerank_tip"
#       }
#     },
#     {
#       "Type": "checkbox",
#       "Value": {
#         "Key": "show_preview",
#         "Label": "i18n:set_show_preview",
#         "DefaultValue": "false",
#         "Tooltip": "i18n:set_show_preview_tip"
#       }
#     },
#     {
#       "Type": "head",
#       "Value": {
#         "Content": "i18n:head_advanced",
#         "Tooltip": "i18n:head_advanced_tip"
#       }
#     },
#     {
#       "Type": "select",
#       "Value": {
#         "Key": "model",
#         "Label": "i18n:set_model",
#         "DefaultValue": "d1.3-ultra",
#         "Tooltip": "i18n:set_model_tip",
#         "Options": [
#           {
#             "Label": "i18n:opt_model_d13_ultra",
#             "Value": "d1.3-ultra"
#           },
#           {
#             "Label": "i18n:opt_model_d12",
#             "Value": "d1.2"
#           },
#           {
#             "Label": "i18n:opt_model_d12_ultra",
#             "Value": "d1.2-ultra"
#           }
#         ]
#       }
#     },
#     {
#       "Type": "select",
#       "Value": {
#         "Key": "confidence_threshold",
#         "Label": "i18n:set_confidence_threshold",
#         "DefaultValue": "0.35",
#         "Tooltip": "i18n:set_confidence_threshold_tip",
#         "Options": [
#           {
#             "Label": "i18n:opt_thresh_025",
#             "Value": "0.25"
#           },
#           {
#             "Label": "i18n:opt_thresh_035",
#             "Value": "0.35"
#           },
#           {
#             "Label": "i18n:opt_thresh_050",
#             "Value": "0.50"
#           },
#           {
#             "Label": "i18n:opt_thresh_065",
#             "Value": "0.65"
#           }
#         ]
#       }
#     },
#     {
#       "Type": "select",
#       "Value": {
#         "Key": "max_recommendations",
#         "Label": "i18n:set_max_recommendations",
#         "DefaultValue": "4",
#         "Tooltip": "i18n:set_max_recommendations_tip",
#         "Options": [
#           {
#             "Label": "i18n:opt_max_2",
#             "Value": "2"
#           },
#           {
#             "Label": "i18n:opt_max_4",
#             "Value": "4"
#           },
#           {
#             "Label": "i18n:opt_max_6",
#             "Value": "6"
#           },
#           {
#             "Label": "i18n:opt_max_8",
#             "Value": "8"
#           }
#         ]
#       }
#     },
#     {
#       "Type": "textbox",
#       "Value": {
#         "Key": "excluded_plugins",
#         "Label": "i18n:set_excluded_plugins",
#         "DefaultValue": "",
#         "Tooltip": "i18n:set_excluded_plugins_tip",
#         "MaxLines": 1
#       }
#     }
#   ],
#   "I18n": {
#     "en_US": {
#       "lang_code": "en_US",
#       "plugin_name": "Decision Router",
#       "plugin_description": "Route natural-language requests globally or with dr and ask, using SubQ and Liquid with optional launcher context.",
#       "cmd_plugins": "List available plugins",
#       "cmd_refresh": "Reload the plugin catalog",
#       "cmd_status": "Show routing status",
#       "cmd_clear": "Clear the decision cache",
#       "set_api_key": "Liquid API Key",
#       "set_api_key_tip": "Bearer key for Liquid AI. A blank value uses LIQUID_API_KEY.",
#       "set_model": "Decision model",
#       "set_model_tip": "Choose a preset or enter a custom model ID.",
#       "set_custom_model": "Custom model",
#       "set_custom_model_tip": "Model ID used when Custom model is selected.",
#       "set_api_base_url": "API endpoint",
#       "set_api_base_url_tip": "Full System One decision URL. Routing sends the request text and plugin choices to this endpoint.",
#       "set_custom_trigger_keywords": "Additional triggers",
#       "set_custom_trigger_keywords_tip": "Separate extra launcher triggers with commas or spaces.",
#       "set_confidence_threshold": "Confidence threshold",
#       "set_confidence_threshold_tip": "Minimum confidence for a recommendation, from 0 to 1.",
#       "set_debounce_ms": "Debounce (ms)",
#       "set_debounce_ms_tip": "Delay before routing while typing. Built-in triggers have a 250 ms minimum.",
#       "set_timeout_ms": "Request timeout (ms)",
#       "set_timeout_ms_tip": "Time budget per decision, from 500 to 30000 ms.",
#       "set_cache_ttl_sec": "Cache lifetime (seconds)",
#       "set_cache_ttl_sec_tip": "Reuse decisions for this many seconds. Use 0 to disable caching.",
#       "set_max_recommendations": "Maximum recommendations",
#       "set_max_recommendations_tip": "Show up to 1–10 recommendations.",
#       "set_include_system_plugins": "Include system plugins",
#       "set_include_system_plugins_tip": "Include enabled Wox system plugins in the routing catalog.",
#       "set_show_preview": "Show detail preview panel",
#       "set_show_preview_tip": "Display a right-side Markdown panel with candidate probabilities and extracted parameters.",
#       "set_excluded_plugins": "Excluded plugins",
#       "set_excluded_plugins_tip": "Separate names, IDs, or trigger keywords with commas or new lines.",
#       "set_routing_mode": "Routing mode",
#       "set_routing_mode_tip": "Choose one engine or combine SubQ and Liquid.",
#       "set_subq_api_key": "SubQ API key",
#       "set_subq_api_key_tip": "Uses SUBQ_API_KEY when left blank.",
#       "set_subq_model": "SubQ model",
#       "set_subq_model_tip": "Choose a Snap preset or a custom model.",
#       "set_subq_custom_model": "Custom SubQ model",
#       "set_subq_custom_model_tip": "Model ID used when Custom is selected.",
#       "set_subq_base_url": "SubQ endpoint",
#       "set_subq_base_url_tip": "Full Decisions API URL.",
#       "set_liquid_param_model": "Liquid extraction model",
#       "set_liquid_param_model_tip": "Used for parameter extraction in Dual Fast mode. Same uses the main Liquid model.",
#       "cmd_prefs": "View or reset learned routing preferences",
#       "head_engine": "Decision engines",
#       "head_engine_tip": "Choose a routing mode and configure its API keys.",
#       "head_smart": "Smart routing",
#       "head_smart_tip": "Control where routing runs and how it uses context.",
#       "head_advanced": "Advanced",
#       "head_advanced_tip": "Tune the model and filter recommendations.",
#       "set_global_routing": "Route natural-language queries globally",
#       "set_global_routing_tip": "Allow matching natural-language queries without a trigger keyword.",
#       "set_share_context": "Share context with providers",
#       "set_share_context_tip": "May include app, page host/path, clipboard type/host, up to 48 selected characters and tool result snippets. Queries and plugin choices are still sent when off.",
#       "set_context_awareness": "Use launcher context",
#       "set_context_awareness_tip": "Use the active app and relevant page, clipboard, or selection context for routing.",
#       "set_semantic_rerank": "Use semantic reranking",
#       "set_semantic_rerank_tip": "Use context, preference history, and optional SubQ scoring to rank close matches.",
#       "opt_mode_dual_fast": "Dual Fast · SubQ route + Liquid extract",
#       "opt_mode_dual_ensemble": "Dual Ensemble · SubQ + Liquid",
#       "opt_mode_subq": "SubQ Snap only",
#       "opt_mode_liquid": "Liquid AI only",
#       "opt_model_d13_ultra": "d1.3-ultra",
#       "opt_model_d12": "d1.2",
#       "opt_model_d12_ultra": "d1.2-ultra",
#       "opt_thresh_025": "25%",
#       "opt_thresh_035": "35%",
#       "opt_thresh_050": "50%",
#       "opt_thresh_065": "65%",
#       "opt_max_2": "2",
#       "opt_max_4": "4",
#       "opt_max_6": "6",
#       "opt_max_8": "8"
#     },
#     "zh_CN": {
#       "lang_code": "zh_CN",
#       "plugin_name": "智能路由",
#       "plugin_description": "使用 SubQ 和 Liquid 识别自然语言指令，支持全局路由、dr 与 ask 触发词，以及可选的上下文识别。",
#       "cmd_plugins": "列出可用插件",
#       "cmd_refresh": "重新发现插件",
#       "cmd_status": "显示路由状态",
#       "cmd_clear": "清除决策缓存",
#       "set_api_key": "Liquid API 密钥",
#       "set_api_key_tip": "填写 Liquid AI 的 Bearer 密钥。留空时使用 LIQUID_API_KEY。",
#       "set_model": "决策模型",
#       "set_model_tip": "选择预设模型，或填写自定义模型 ID。",
#       "set_custom_model": "自定义模型",
#       "set_custom_model_tip": "选择自定义模型时使用此 ID。",
#       "set_api_base_url": "API 端点",
#       "set_api_base_url_tip": "填写完整的 System One 决策网址。路由时会向该端点发送查询文本及插件选项。",
#       "set_custom_trigger_keywords": "附加触发词",
#       "set_custom_trigger_keywords_tip": "用逗号或空格分隔额外的启动器触发词。",
#       "set_confidence_threshold": "置信度阈值",
#       "set_confidence_threshold_tip": "推荐结果需要达到的置信度，范围为 0 到 1。",
#       "set_debounce_ms": "防抖时间（毫秒）",
#       "set_debounce_ms_tip": "输入时等待多久再发起路由。内置触发词至少等待 250 毫秒。",
#       "set_timeout_ms": "请求超时（毫秒）",
#       "set_timeout_ms_tip": "单次决策的时间上限，范围为 500 到 30000 毫秒。",
#       "set_cache_ttl_sec": "缓存有效期（秒）",
#       "set_cache_ttl_sec_tip": "在这段时间内重复使用决策结果。填 0 可关闭缓存。",
#       "set_max_recommendations": "推荐数量上限",
#       "set_max_recommendations_tip": "可将结果条数上限设为 1 至 10。",
#       "set_include_system_plugins": "包含系统插件",
#       "set_include_system_plugins_tip": "将已启用的 Wox 系统插件加入路由目录。",
#       "set_show_preview": "显示右侧详情预览",
#       "set_show_preview_tip": "在结果右侧展示候选插件概率分布与提取参数详情。",
#       "set_excluded_plugins": "排除插件",
#       "set_excluded_plugins_tip": "填写插件名称、ID 或触发词，用逗号或换行分隔。",
#       "set_routing_mode": "路由模式",
#       "set_routing_mode_tip": "可使用单个引擎，也可组合 SubQ 和 Liquid。",
#       "set_subq_api_key": "SubQ API 密钥",
#       "set_subq_api_key_tip": "留空时读取 SUBQ_API_KEY。",
#       "set_subq_model": "SubQ 模型",
#       "set_subq_model_tip": "选择 Snap 预设或自定义模型。",
#       "set_subq_custom_model": "自定义 SubQ 模型",
#       "set_subq_custom_model_tip": "选择自定义时使用此模型 ID。",
#       "set_subq_base_url": "SubQ 端点",
#       "set_subq_base_url_tip": "填写完整的 Decisions API 网址。",
#       "set_liquid_param_model": "Liquid 参数提取模型",
#       "set_liquid_param_model_tip": "双引擎快速模式使用此模型提取参数，same 表示使用 Liquid 主模型。",
#       "cmd_prefs": "查看或清除已学习的路由偏好",
#       "head_engine": "决策引擎",
#       "head_engine_tip": "选择路由模式并配置对应的 API 密钥。",
#       "head_smart": "智能路由",
#       "head_smart_tip": "设置触发范围和上下文使用方式。",
#       "head_advanced": "高级",
#       "head_advanced_tip": "设置模型并筛选推荐结果。",
#       "set_global_routing": "全局识别自然语言指令",
#       "set_global_routing_tip": "在未输入触发词时识别自然语言指令。",
#       "set_share_context": "允许向模型发送上下文摘要",
#       "set_share_context_tip": "可能包含应用名、网页域名与路径、剪贴板类型或域名、选中文本前 48 字及工具搜索结果摘要。关闭时仍发送查询和插件选项。",
#       "set_context_awareness": "使用当前上下文",
#       "set_context_awareness_tip": "参考前台应用，以及查询涉及的网页、剪贴板或选区。",
#       "set_semantic_rerank": "启用语义重排",
#       "set_semantic_rerank_tip": "结合上下文、历史偏好及可选的 SubQ 评分调整相近结果。",
#       "opt_mode_dual_fast": "双引擎快速 · SubQ 路由，Liquid 提取",
#       "opt_mode_dual_ensemble": "双引擎融合 · SubQ 与 Liquid",
#       "opt_mode_subq": "仅 SubQ Snap",
#       "opt_mode_liquid": "仅 Liquid AI",
#       "opt_model_d13_ultra": "d1.3-ultra",
#       "opt_model_d12": "d1.2",
#       "opt_model_d12_ultra": "d1.2-ultra",
#       "opt_thresh_025": "25%",
#       "opt_thresh_035": "35%",
#       "opt_thresh_050": "50%",
#       "opt_thresh_065": "65%",
#       "opt_max_2": "2",
#       "opt_max_4": "4",
#       "opt_max_6": "6",
#       "opt_max_8": "8"
#     }
#   },
#   "TriggerDebounceMs": {
#     "dr": 220,
#     "ask": 220
#   }
# }

from __future__ import annotations

import asyncio
import base64
import ctypes
from collections import Counter, OrderedDict
from dataclasses import dataclass, field, replace
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import sqlite3
import ssl
import sys
import time
import threading
import tempfile
from typing import Any, Awaitable, Callable, Protocol
import urllib.parse
import urllib.request

from wox_plugin import (
    ActionContext, ChangeQueryParam, Context, CopyParams, CopyType,
    GetPluginInfoOption, GetPluginInfoResult, InvokePluginToolOption,
    ListPluginToolsOption, ListPluginToolsResult, LogLevel, Plugin,
    PluginInitParams, PublicAPI, Query, QueryResponse, QueryType,
    RefreshQueryParam, RegisterTriggerKeywordOption, Result, ResultAction,
    ResultActionType, ResultTail, ResultTailTextCategory, ResultTailType,
    SetSettingOption, UnregisterTriggerKeywordOption, WoxImage, WoxPreview, WoxPreviewType,
)

PLUGIN_ID = "8c4f1d2e-7b6a-4e91-a3c5-9d8e2f10b4a7"
WEB_SEARCH_ID = "c1e350a7-c521-4dc3-b4ff-509f720fde86"
CALCULATOR_ID = "bd723c38-f28d-4152-8621-76fd21d6456e"
CONVERTER_ID = "a48dc5f0-dab9-4112-b883-b68129d6782b"
DEFAULT_URL = "https://api.liquid.ai/decisions/v1/systemone"
BUILTIN_TRIGGERS = {"dr", "ask"}
CORE_DEBOUNCE_MS = 350
EXPLICIT_DEBOUNCE_MS = 220
SUBQ_URL = "https://api.subq.ai/v1/systemone"
SUBQ_MODEL = "subq-snap-1.3"
ROUTING_MODES = {"dual_fast", "dual_ensemble", "liquid", "subq"}
CATALOG_TTL = 60


def string(value: Any) -> str:
    return value.strip() if isinstance(value, str) else ""


def mapping(value: Any) -> dict:
    return value if isinstance(value, dict) else {}


def sequence(value: Any) -> list:
    return value if isinstance(value, list) else []


def unique_strings(values) -> list[str]:
    return list(dict.fromkeys(filter(None, map(string, values))))


def number(value: Any, default, lower, upper):
    try:
        parsed = type(default)(value)
    except (TypeError, ValueError, OverflowError):
        return default
    return max(lower, min(parsed, upper)) if parsed == parsed else default


def enabled(value: Any) -> bool:
    return str(value).strip().casefold() in {"true", "yes", "on", "1"}


def digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def normalized(value: str) -> str:
    # Preserve casing and internal spaces for paths, quoted strings and expressions.
    return value.strip()


POLITE_PREFIX = re.compile(r"^(?:(?:请帮我|麻烦帮我|请问|帮我|麻烦|请)\s*|(?:please|help\s+me|can\s+you)\s+)+", re.I)
TRAILING_PUNCT = re.compile(r"[？?!！。.，,]+$")
COMPLEX_CLAUSE = re.compile(r"并且|但是|然后|或者|如果|的话|\band then\b", re.I)


def canonical_text(raw_query: str) -> str:
    text = " ".join(raw_query.split())
    text = TRAILING_PUNCT.sub("", text).rstrip()
    return POLITE_PREFIX.sub("", text).strip()


def canonical_query(raw_query: str) -> str:
    return canonical_text(raw_query).casefold()


def original_case_slot(text: str, prefix: str, suffix: str) -> str:
    folded = text.casefold()
    stop = len(folded) - len(suffix)
    if not folded.startswith(prefix) or not folded.endswith(suffix) or len(prefix) >= stop:
        return ""
    if len(text) == len(folded):
        return text[len(prefix):stop].strip()
    # Casefold can expand characters such as ß. Map only complete characters back.
    offsets = {0: 0}
    folded_index = 0
    for index, letter in enumerate(text, start=1):
        folded_index += len(letter.casefold())
        offsets[folded_index] = index
    if len(prefix) not in offsets or stop not in offsets:
        return ""
    return text[offsets[len(prefix)]:offsets[stop]].strip()


def redact(value: str, key: str) -> str:
    if not key:
        return value
    marker = "[redacted]" if key not in "[redacted]" else ""
    return value.replace(key, marker)


def redact_keys(value: str, *keys: str) -> str:
    for key in sorted(filter(None, keys), key=len, reverse=True):
        value = redact(value, key)
    return value


@dataclass
class RouterConfig:
    api_key: str = field(default="", repr=False)
    model: str = "d1.3-ultra"
    custom_model: str = ""
    api_base_url: str = DEFAULT_URL
    custom_trigger_keywords: list[str] = field(default_factory=list)
    confidence_threshold: float = 0.35
    debounce_ms: int = EXPLICIT_DEBOUNCE_MS
    timeout_ms: int = 5000
    cache_ttl_sec: int = 300
    max_recommendations: int = 4
    include_system_plugins: bool = True
    excluded_plugins: set[str] = field(default_factory=set)
    show_preview: bool = False
    global_routing: bool = True
    context_awareness: bool = True
    share_context: bool = False
    semantic_rerank: bool = True
    routing_mode: str = "dual_fast"
    subq_api_key: str = field(default="", repr=False)
    subq_model: str = SUBQ_MODEL
    subq_custom_model: str = ""
    subq_base_url: str = SUBQ_URL
    liquid_param_model: str = "d1.2"

    @property
    def effective_subq_model(self) -> str:
        return (self.subq_custom_model if self.subq_model == "custom" else self.subq_model) or SUBQ_MODEL

    @property
    def effective_liquid_param_model(self) -> str:
        return self.effective_model if self.liquid_param_model == "same" else self.liquid_param_model

    @property
    def active_mode(self) -> str:
        if self.routing_mode == "liquid":
            return "liquid" if self.api_key else ""
        if self.routing_mode == "subq":
            return "subq" if self.subq_api_key else ""
        if self.api_key and self.subq_api_key:
            return self.routing_mode
        return "liquid" if self.api_key else "subq" if self.subq_api_key else ""

    def redact(self, value: str) -> str:
        return redact_keys(value, self.api_key, self.subq_api_key)

    @property
    def effective_model(self) -> str:
        model = self.model.strip()
        if model == "custom":
            return self.custom_model.strip() or "d1.3-ultra"
        return model or "d1.3-ultra"

    @classmethod
    def from_settings(cls, settings: dict[str, str]) -> RouterConfig:
        def read(key: str) -> str:
            return string(settings.get(key))

        triggers = unique_strings(re.split(r"[\s,，;；]+", read("custom_trigger_keywords").casefold()))
        mode = read("routing_mode")
        return cls(
            api_key=read("api_key") or string(os.environ.get("LIQUID_API_KEY")),
            model=read("model") or "d1.3-ultra",
            custom_model=read("custom_model"),
            api_base_url=string(os.environ.get("DECISION_ROUTER_LIQUID_URL")) or read("api_base_url") or DEFAULT_URL,
            custom_trigger_keywords=[t for t in triggers if t not in BUILTIN_TRIGGERS and "*" not in t],
            confidence_threshold=number(read("confidence_threshold"), 0.35, 0.0, 1.0),
            debounce_ms=number(read("debounce_ms"), EXPLICIT_DEBOUNCE_MS, 0, 5000),
            timeout_ms=number(read("timeout_ms"), 5000, 500, 30000),
            cache_ttl_sec=number(read("cache_ttl_sec"), 300, 0, 86400),
            max_recommendations=number(read("max_recommendations"), 4, 1, 10),
            include_system_plugins=enabled(read("include_system_plugins") or "true"),
            show_preview=enabled(read("show_preview") or "false"),
            global_routing=enabled(read("global_routing") or "true"),
            share_context=enabled(read("share_context") or "false"),
            context_awareness=enabled(read("context_awareness") or "true"),
            semantic_rerank=enabled(read("semantic_rerank") or "true"),
            routing_mode=mode if mode in ROUTING_MODES else "dual_fast",
            subq_api_key=read("subq_api_key") or string(os.environ.get("SUBQ_API_KEY")),
            subq_model=string(os.environ.get("DECISION_ROUTER_SUBQ_MODEL")) or read("subq_model") or SUBQ_MODEL,
            subq_custom_model=read("subq_custom_model"),
            subq_base_url=string(os.environ.get("DECISION_ROUTER_SUBQ_URL")) or read("subq_base_url") or SUBQ_URL,
            liquid_param_model=string(os.environ.get("DECISION_ROUTER_PARAM_MODEL")) or read("liquid_param_model") or "d1.2",
            excluded_plugins=set(unique_strings(re.split(r"[,，;；\r\n]+", read("excluded_plugins").casefold()))),
        )


@dataclass
class PluginCommandInfo:
    command: str
    description: str = ""
    aliases: list[str] = field(default_factory=list)


@dataclass
class PluginDescriptor:
    plugin_id: str
    name: str
    description: str = ""
    trigger_keywords: list[str] = field(default_factory=list)
    primary_trigger: str = ""
    commands: list[PluginCommandInfo] = field(default_factory=list)
    icon: WoxImage | None = None
    is_system: bool = False
    source: str = ""
    tools: list[dict[str, Any]] = field(default_factory=list)
    extra_hints: list[str] = field(default_factory=list)
    search_engines: dict[str, str] = field(default_factory=dict)

    def build_criteria_text(self) -> str:
        def clip(text: str, limit: int) -> str:
            if len(text) <= limit:
                return text
            if limit <= 1:
                return text[:limit]
            head = text[:limit - 1]
            boundary = head.rfind(" ")
            return (head[:boundary] if boundary >= limit * 0.75 else head).rstrip(",;:") + "…"

        commands = ",".join(command.command for command in self.commands[:5] if command.command)
        engines = ",".join(list(self.search_engines)[:4])
        suffix = (f" [{commands}]" if commands else "") + (f" engines:{engines}" if engines else "")
        name = clip(" ".join(self.name.split()), 55)
        suffix = clip(suffix, max(0, 115 - len(name) - 2))
        description = clip(" ".join(self.description.split()), max(0, 115 - len(name) - 2 - len(suffix)))
        return (f"{name}: {description}".rstrip() if description else name) + suffix

    def build_target_query(self, extracted_param: str, preferred_trigger: str = "") -> str:
        trigger = preferred_trigger or self.primary_trigger
        param = extracted_param.strip()
        return f"{trigger} {param}" if trigger and trigger != "*" else param


@dataclass
class PluginCatalogSnapshot:
    plugins: list[PluginDescriptor]
    by_id: dict[str, PluginDescriptor]
    by_choice_key: dict[str, PluginDescriptor]
    fingerprint: str
    built_at: float
    discovery_stats: dict[str, int]
    exact_triggers: dict[str, PluginDescriptor] = field(init=False)

    def __post_init__(self) -> None:
        owners = {}
        ambiguous = set()
        for plugin in self.plugins:
            for trigger in set(t.casefold() for t in plugin.trigger_keywords) - {"*", ""}:
                if trigger in owners:
                    ambiguous.add(trigger)
                owners[trigger] = plugin
        self.exact_triggers = {trigger: plugin for trigger, plugin in owners.items() if trigger not in ambiguous}


SECRET_PATTERNS = re.compile(
    r"eyJ[A-Za-z0-9_-]{5,}(?:\.[A-Za-z0-9_-]+){1,2}|sk-[A-Za-z0-9_-]{12,}"
    r"|(?:gh[pousr]_|github_pat_)[A-Za-z0-9_-]+|AKIA[0-9A-Z]{16}"
    r"|\bBearer\s+[^\s,;]+|\b(?:api[_ -]?key|password|access[_-]?token|refresh[_-]?token|id[_-]?token|token|secret|signature)\s*[:=]\s*[^\s,;]+",
    re.IGNORECASE,
)
PAGE_CUE = re.compile(r"当前(?:网?页|页面)|这个(?:网页|页面)|\bthis (?:page|url|webpage)\b", re.I)
CLIP_CUE = re.compile(r"剪贴板|刚(?:才)?复制|\b(?:clipboard|copied|this link)\b|这个链接", re.I)
SELECTION_CUE = re.compile(r"选中|高亮|\b(?:selected|selection|highlighted)\b", re.I)
CN_INTENT = re.compile(
    "帮我|找一下|查一下|搜一下|搜索|查找|找找|打开|切到|切换|看看|显示|列出|复制|翻译|转换|计算(?!器)|算一下|"
    "收藏|保存|记一下|截图|截个图|关闭|播放|暂停|怎么|如何|什么是|哪里|在哪|刚才|之前|昨天|最近|把|有哪些"
)
EN_INTENT = re.compile(
    r"\b(?:find|search|look up|open|switch to|show|list|copy|translate|convert|calculate|save|bookmark|"
    r"screenshot|close|play|pause|where is|what is|how to|help me|recent|yesterday|downloaded|saved|copied|clipboard|selected)\b", re.I
)
CJK = re.compile(r"[\u3400-\u9fff]")
EN_WORD = re.compile(r"[A-Za-z]+(?:['’-][A-Za-z]+)*")
HOST_OR_FILE = re.compile(r"(?:localhost|(?:[\w*-]+\.)+[A-Za-z0-9*-]+)(?::\d+)?(?:[/#?]\S*)?", re.I)
FILE_PATH = re.compile(r"^(?:[A-Za-z]:[\\/]|\\\\|~[/\\]|\.{1,2}[/\\]|/)")
FILE_NAME = re.compile(r"[^:<>|?\r\n]+\.[A-Za-z0-9*]{1,12}", re.I)
MATH = re.compile(r"(?:0[xX][0-9a-fA-F]+|[\d\s.eE+*/%()^\-]+)")
COLOR = re.compile(r"#[0-9a-f]{3,8}|rgba?\s*\([\d.,%\s]+\)", re.I)
CODE = re.compile(r"(?:--?[a-z][\w-]*|[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*\([^\n]*\)|[\w]+_[\w]+)", re.I)


def sensitive(text: str, config: RouterConfig) -> bool:
    if config.redact(text) != text or SECRET_PATTERNS.search(text):
        return True
    decoded = urllib.parse.unquote(text)
    if decoded != text and (config.redact(decoded) != decoded or SECRET_PATTERNS.search(decoded)):
        return True
    if re.match(r"https?://", text, re.I):
        try:
            return urllib.parse.urlsplit(text).username is not None
        except ValueError:
            return True
    return False


def is_url(text: str) -> bool:
    try:
        url = urllib.parse.urlsplit(text)
        return url.scheme in {"http", "https"} and bool(url.hostname) and not re.search(r"\s", text)
    except ValueError:
        return False


def context_cue(text: str) -> str:
    for kind, pattern in (("page", PAGE_CUE), ("clipboard", CLIP_CUE), ("selection", SELECTION_CUE)):
        if pattern.search(text):
            return kind
    return ""


class SmartIntentGate:
    @staticmethod
    def should_route(raw_query: str, catalog: PluginCatalogSnapshot | None, config: RouterConfig) -> bool:
        if not config.global_routing or not config.active_mode:
            return False
        text = raw_query.strip()
        if len(text) < 2:
            return False
        first = text.split(maxsplit=1)[0].casefold()
        if first in COMMANDS or first in BUILTIN_TRIGGERS or (catalog and first in catalog.exact_triggers):
            return False
        if (re.match(r"^(?:https?://|www\.)\S", text, re.I) or HOST_OR_FILE.fullmatch(text)
                or FILE_PATH.match(text) or MATH.fullmatch(text) or COLOR.fullmatch(text) or CODE.fullmatch(text)):
            return False
        if not re.search(r"\s", text) and text.isascii() and not EN_INTENT.fullmatch(text):
            return False
        if (CN_INTENT.search(text) or EN_INTENT.search(text) or context_cue(text)
                or MATH_INTENT.match(canonical_text(text)) or re.search(r"搜|查找", text)):
            return True
        if FILE_NAME.fullmatch(text.strip("\"'")):
            return False
        return ((len(CJK.findall(text)) >= 6 and bool(re.search(r"的|了|把|给|在|到|里|中|一下|吗|呢|[?？]", text)))
                or len(EN_WORD.findall(text)) >= 4)


@dataclass(frozen=True)
class QueryContextSnapshot:
    active_window_title: str = field(default="", repr=False)
    active_window_pid: int = 0
    active_browser_url: str = field(default="", repr=False)
    app_name: str = ""
    app_family: str = "other"
    selection_type: str = ""
    selection_text: str = field(default="", repr=False)
    selection_files: tuple[str, ...] = field(default=(), repr=False)
    selection_redacted: bool = False
    clipboard_kind: str = "empty"
    clipboard_text: str = field(default="", repr=False)
    cue: str = ""
    is_selection: bool = False

    def prompt(self) -> str:
        parts = []
        if self.app_family != "other":
            parts.append(f"app={self.app_name or self.app_family}")
        if self.cue == "page" and self.active_browser_url:
            site = urllib.parse.urlsplit(self.active_browser_url)
            parts.append(f"url={site.hostname}{site.path[:65]}")
        if self.cue == "clipboard" and self.clipboard_kind not in {"empty", "redacted"}:
            hint = urllib.parse.urlsplit(self.clipboard_text).hostname if self.clipboard_kind == "url" else ""
            parts.append(f"clip={self.clipboard_kind}" + (f"({hint})" if hint else ""))
        if self.is_selection and self.selection_type and not self.selection_redacted:
            selection_hint = self.selection_type
            if self.selection_files:
                suffix = Path(self.selection_files[0]).suffix
                if suffix and len(suffix) <= 12 and suffix[1:].isalnum():
                    selection_hint += f"({suffix})"
            elif is_url(self.selection_text):
                selection_hint = f"url({urllib.parse.urlsplit(self.selection_text).hostname})"
            elif self.selection_text:
                selection_hint += "(" + " ".join(self.selection_text.split())[:48] + ")"
            parts.append(f"selection={selection_hint}")
        return " | ".join(parts)[:150]

    def prompt_sig(self) -> str:
        return digest(json.dumps([
            self.cue, self.is_selection, self.prompt(), self.active_browser_url if self.cue == "page" else "",
            self.clipboard_text, self.clipboard_kind, self.selection_text, self.selection_files, self.selection_redacted,
        ], ensure_ascii=False))

    def resolve(self, plugin: PluginDescriptor) -> tuple[str | None, str]:
        if self.cue == "page" and self.active_browser_url:
            return self.active_browser_url, "page"
        if self.cue == "clipboard":
            if plugin.plugin_id == "5f815d98-27f5-488d-a756-c317ea39935b":
                return "", "clipboard"
            if self.clipboard_text:
                return self.clipboard_text, "clipboard"
        if self.is_selection and (self.selection_text or self.selection_files):
            return self.selection_text or " ".join(self.selection_files), "selection"
        return None, ""


APP_FAMILIES = {
    "browser": {"chrome", "msedge", "firefox", "brave", "vivaldi", "opera", "zen", "arc"},
    "editor": {"code", "cursor", "notepad", "notepad++", "devenv", "idea64", "sublime_text", "windsurf"},
    "chat": {"wechat", "weixin", "qq", "slack", "discord", "teams", "ms-teams", "telegram", "chatgpt"},
    "notes": {"obsidian", "notion", "onenote", "logseq"},
    "explorer": {"explorer", "everything", "totalcmd", "dopus"},
    "terminal": {"windowsterminal", "cmd", "powershell", "pwsh", "wezterm-gui", "alacritty"},
}


def process_exe(pid: int) -> str:
    if sys.platform != "win32" or pid <= 0:
        return ""
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.OpenProcess.argtypes = [ctypes.c_uint32, ctypes.c_int, ctypes.c_uint32]
    kernel.OpenProcess.restype = ctypes.c_void_p
    kernel.QueryFullProcessImageNameW.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_wchar_p,
                                                  ctypes.POINTER(ctypes.c_uint32)]
    kernel.CloseHandle.argtypes = [ctypes.c_void_p]
    handle = kernel.OpenProcess(0x1000, False, pid)
    if not handle:
        return ""
    try:
        buffer = ctypes.create_unicode_buffer(1024)
        size = ctypes.c_uint32(len(buffer))
        if kernel.QueryFullProcessImageNameW(handle, 0, buffer, ctypes.byref(size)):
            return Path(buffer.value).stem.casefold()
        return ""
    finally:
        kernel.CloseHandle(handle)


def clipboard_read() -> str:
    if sys.platform != "win32":
        return ""
    user = ctypes.WinDLL("user32", use_last_error=True)
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    user.OpenClipboard.argtypes = [ctypes.c_void_p]
    user.GetClipboardData.argtypes = [ctypes.c_uint]
    user.GetClipboardData.restype = ctypes.c_void_p
    kernel.GlobalLock.argtypes = [ctypes.c_void_p]
    kernel.GlobalLock.restype = ctypes.c_void_p
    kernel.GlobalUnlock.argtypes = [ctypes.c_void_p]
    kernel.GlobalSize.argtypes = [ctypes.c_void_p]
    kernel.GlobalSize.restype = ctypes.c_size_t
    for attempt in range(3):
        if user.OpenClipboard(None):
            break
        if attempt < 2:
            time.sleep(0.008)
    else:
        return ""
    try:
        if not user.IsClipboardFormatAvailable(13):
            return ""
        handle = user.GetClipboardData(13)
        size = kernel.GlobalSize(handle) if handle else 0
        if not 0 < size <= 131072:
            return ""
        pointer = kernel.GlobalLock(handle)
        if not pointer:
            return ""
        try:
            return ctypes.wstring_at(pointer, size // ctypes.sizeof(ctypes.c_wchar)).split("\0", 1)[0]
        finally:
            kernel.GlobalUnlock(handle)
    finally:
        user.CloseClipboard()


class ContextCollector:
    def __init__(self, env_reader=None, clipboard_reader=None) -> None:
        self.env_reader = env_reader or (lambda query: getattr(query, "env", None))
        self.clipboard_reader = clipboard_reader or clipboard_read
        self._app_cache: OrderedDict[tuple[int, str], tuple[float, str]] = OrderedDict()

    @staticmethod
    def classify_clipboard(text: str) -> str:
        if not text:
            return "empty"
        if is_url(text):
            return "url"
        if FILE_PATH.match(text):
            return "file_path"
        if MATH.fullmatch(text):
            return "math"
        if CODE.fullmatch(text) or "\n" in text and any(c in text for c in "{}();"):
            return "code"
        return "short_text" if len(text) <= 80 else "long_text"

    async def collect(self, query: Query, config: RouterConfig, raw_query: str = "") -> QueryContextSnapshot:
        selection_mode = query.type == QueryType.SELECTION
        cue = context_cue(raw_query or string(getattr(query, "search", "")))
        if not config.context_awareness:
            return QueryContextSnapshot(cue=cue, is_selection=selection_mode)
        try:
            env = self.env_reader(query)
            if hasattr(env, "__await__"):
                env = await env
        except Exception:
            env = None

        def env_value(key: str, default=None):
            return env.get(key, default) if isinstance(env, dict) else getattr(env, key, default)

        title = string(env_value("active_window_title"))
        title = "" if sensitive(title, config) else title[:200]
        pid = number(env_value("active_window_pid"), 0, 0, 2**32 - 1)
        app = string(env_value("app_name")).casefold()
        if pid and not app:
            key = (pid, title)
            cached = self._app_cache.get(key)
            if cached and cached[0] > time.monotonic():
                app = cached[1]
            else:
                try:
                    app = process_exe(pid)
                except (OSError, ValueError):
                    app = ""
                self._app_cache[key] = (time.monotonic() + 20, app)
            self._app_cache.move_to_end(key)
            while len(self._app_cache) > 64:
                self._app_cache.popitem(last=False)
        app = app.removesuffix(".exe")
        family = next((family for family, names in APP_FAMILIES.items() if app in names), "other")
        url = string(env_value("active_browser_url"))
        url = url if len(url) <= 2048 and is_url(url) and not sensitive(url, config) else ""
        if url and family == "other":
            family = "browser"
        selection = getattr(query, "selection", None) if selection_mode else None
        kind = getattr(selection, "type", "")
        kind = getattr(kind, "value", kind)
        kind = "file" if kind in {"file", "files"} else "text" if kind == "text" else ""
        selected = string(getattr(selection, "text", "")) if kind == "text" else ""
        paths = tuple(path for path in (getattr(selection, "file_paths", []) or []) if isinstance(path, str)) if kind == "file" else ()
        selection_redacted = sensitive(selected, config) or any(sensitive(path, config) for path in paths)
        if selection_redacted:
            selected, paths = "", ()
        clip = ""
        clip_kind = "empty"
        if cue == "clipboard":
            try:
                clip = await asyncio.to_thread(self.clipboard_reader)
                if hasattr(clip, "__await__"):
                    clip = await clip
                clip = string(clip)
                if sensitive(clip, config):
                    clip_kind, clip = "redacted", ""
                else:
                    clip_kind = self.classify_clipboard(clip)
            except Exception:
                clip = ""
        return QueryContextSnapshot(title, pid, url, app if family != "other" else "", family,
                                    kind, selected[:300], tuple(path for path in paths[:5] if len(path) <= 300),
                                    selection_redacted, clip_kind, clip[:300], cue, selection_mode)


@dataclass
class DecisionRequest:
    raw_query: str
    normalized_query: str
    catalog: PluginCatalogSnapshot
    model: str
    base_url: str
    api_key: str = field(repr=False)
    max_candidates: int = 4
    context_hint: dict[str, Any] = field(default_factory=dict)
    subq_api_key: str = field(default="", repr=False)
    subq_model: str = SUBQ_MODEL
    subq_base_url: str = SUBQ_URL
    liquid_param_model: str = ""
    routing_mode: str = "liquid"
    query_context: QueryContextSnapshot = field(default_factory=QueryContextSnapshot)
    global_query: bool = False
    hint_plugin: PluginDescriptor | None = None
    share_context: bool = False

    def redact(self, value: str) -> str:
        return redact_keys(value, self.api_key, self.subq_api_key)


@dataclass
class RouteCandidate:
    plugin: PluginDescriptor
    probability: float
    extracted_query: str
    target_query: str
    reason: str
    below_threshold: bool = False
    is_fallback: bool = False
    preferred_trigger: str = ""
    context_badge: str = ""
    rank_score: float | None = None
    command_hint: str = ""


@dataclass
class DecisionResult:
    candidates: list[RouteCandidate]
    extracted_param: str
    param_confidence: float
    choice_confidence: float
    provider_name: str
    model: str
    latency_ms: float
    cached: bool = False
    degraded_note: str = ""
    usage: dict[str, Any] = field(default_factory=dict)
    none_won: bool = False
    none_prob: float = 0.0
    needs_param_prob: float | None = None
    semantic_scores: dict[str, float] = field(default_factory=dict)
    template_key: str = ""


@dataclass
class ToolInvocationPlan:
    plugin_id: str
    tool_name: str
    arguments: dict[str, Any]
    rationale: str


class DecisionRouterError(Exception):
    user_title = "Decision routing failed"
    user_subtitle = "Try again."
    retryable = False

    def __init__(self) -> None:
        super().__init__(self.user_title)


class MissingApiKeyError(DecisionRouterError):
    user_title = "Decision engine API key is not set"
    user_subtitle = "Configure a key for the selected engine in Wox Settings, or set LIQUID_API_KEY or SUBQ_API_KEY."


class AuthError(DecisionRouterError):
    user_title = "Decision engine API Key rejected (401/403)"
    user_subtitle = "Check the API key and access to the selected model."


class RateLimitError(DecisionRouterError):
    user_title = "Decision engine rate limit (429)"
    user_subtitle = "Wait briefly before trying again."
    retryable = True

    def __init__(self, retry_after_sec: float | None = None) -> None:
        super().__init__()
        self.retry_after_sec = retry_after_sec


class TimeoutError_(DecisionRouterError):
    user_title = "Decision engine request timeout"
    user_subtitle = "Try again or increase the request timeout in Wox Settings."
    retryable = True


class NetworkError(DecisionRouterError):
    user_title = "Could not connect to the decision engine"
    user_subtitle = "Check the endpoint, network connection and proxy settings."
    retryable = True


class SchemaError(DecisionRouterError):
    user_title = "Unexpected decision engine response"
    user_subtitle = "Verify that the configured URL and model support System One."


class ProviderError(DecisionRouterError):
    user_title = "Decision engine request failed"
    user_subtitle = "Check the endpoint and model in Wox Settings."

    def __init__(self, status: int = 0) -> None:
        self.status = status
        if status:
            self.user_title = f"{self.user_title} (HTTP {status})"
        self.retryable = status >= 500
        if self.retryable:
            self.user_subtitle = "The service returned a server error. Try again shortly."
        super().__init__()


class DecisionProvider(Protocol):
    name: str

    async def decide(self, request: DecisionRequest, *, timeout_sec: float) -> DecisionResult: ...


class ProviderRegistry:
    def __init__(self, db_path: Path | None = None) -> None:
        self._providers: dict[str, DecisionProvider] = {}
        self.client = KeepAliveHTTPClient(db_path if db_path is not None else user_data_directory() / "wox.db")
        self.register(LiquidDecisionProvider(self.client))
        self.register(SubQDecisionProvider(self.client))

    def register(self, provider: DecisionProvider) -> None:
        self._providers[provider.name] = provider

    def get(self, name: str) -> DecisionProvider:
        return self._providers[name]

    def list(self) -> list[str]:
        return list(self._providers)


class CandidateReranker(Protocol):
    def rerank(self, query: str, candidates: list[RouteCandidate],
               catalog: PluginCatalogSnapshot, *, config: RouterConfig | None = None,
               context: QueryContextSnapshot | None = None, scores: dict[str, float] | None = None) -> list[RouteCandidate]: ...


class ExecutionStrategy(Protocol):
    async def execute(self, ctx: Context, target_query: str) -> None: ...


class QueryJumpExecutor:
    def __init__(self, api: PublicAPI) -> None:
        self.api = api

    async def execute(self, ctx: Context, target_query: str) -> None:
        await self.api.change_query(ctx, ChangeQueryParam(query_type=QueryType.INPUT, query_text=target_query))


class PluginToolOrchestrator:
    def __init__(self, api: PublicAPI) -> None:
        self.api = api

    async def list_tools(self, ctx: Context) -> ListPluginToolsResult:
        if not hasattr(self.api, "list_plugin_tools"):
            return ListPluginToolsResult()
        return await self.api.list_plugin_tools(ctx, ListPluginToolsOption())

    def plans(self, plugin: PluginDescriptor) -> list[ToolInvocationPlan]:
        return [ToolInvocationPlan(plugin.plugin_id, t["name"], {}, t["description"]) for t in plugin.tools]

    async def invoke(self, ctx: Context, plan: ToolInvocationPlan) -> Any:
        return await self.api.invoke_plugin_tool(
            ctx, InvokePluginToolOption(plugin_id=plan.plugin_id, name=plan.tool_name, arguments=plan.arguments)
        )


def tool_annotations(annotations: Any) -> dict[str, bool]:
    return {key: (annotations.get(key, False) if isinstance(annotations, dict)
                  else getattr(annotations, key, False))
            for key in ("read_only", "destructive", "requires_ui")}


def user_data_directory() -> Path:
    path = Path(__file__).resolve()
    if path.parent.name == "single-file" and path.parent.parent.name == "plugins":
        return path.parents[2]
    home = Path.home() / ".wox"
    try:
        override = (home / ".userdata.location").read_text(encoding="utf-8-sig").strip()
        if override:
            return Path(override).expanduser()
    except (OSError, UnicodeError):
        pass
    return home / "wox-user"


def read_db(db_path: Path, query: str, params: tuple = ()) -> list[tuple]:
    try:
        # Encode the filesystem path separately from the SQLite URI query.
        uri_path = db_path.resolve().as_uri().removeprefix("file:")
        db = sqlite3.connect(f"file:{uri_path}?mode=ro", uri=True, timeout=0.5)
        try:
            return db.execute(query, params).fetchall()
        finally:
            db.close()
    except (OSError, sqlite3.Error, ValueError):
        return []


def wox_proxy(db_path: Path) -> str:
    platform = {"win32": "windows", "darwin": "darwin", "linux": "linux"}.get(sys.platform, sys.platform)
    flag, url = f"HttpProxyEnabled@{platform}", f"HttpProxyUrl@{platform}"
    settings = dict(read_db(db_path, 'SELECT key, value FROM wox_settings WHERE key IN (?, ?)', (flag, url)))
    return string(settings.get(url)) if enabled(settings.get(flag)) else ""


def endpoint_host(url: str) -> str:
    # Status only displays the hostname. Omit any credentials, paths and URL parameters.
    match = re.fullmatch(r"https?://([^/?#\s]+)(?:[/?#][^\r\n]*)?", url, re.IGNORECASE)
    if not match:
        return ""
    authority = match[1].rsplit("@", 1)[-1]
    if authority.startswith("["):
        return authority.partition("]")[0] + "]" if "]" in authority else ""
    return authority.split(":", 1)[0]


def retry_after_seconds(header: str | None) -> float:
    try:
        delay = float(header or "")
    except ValueError:
        try:
            date = time.strptime(header or "", "%a, %d %b %Y %H:%M:%S GMT")
            # Standard local time on both sides cancels the local UTC offset.
            delay = time.mktime(date[:8] + (0,)) - time.mktime(time.gmtime()[:8] + (0,))
        except (ValueError, OverflowError, OSError):
            return 10.0
    return number(delay, 10.0, 0.0, 60.0)


class KeepAliveHTTPClient:
    IDLE_SECONDS = 120
    MAX_IDLE_PER_ORIGIN = 4

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self.context = ssl.create_default_context()
        self._lock = threading.Lock()
        self._idle: dict[tuple, list[tuple[http.client.HTTPConnection, float]]] = {}
        self._closed = False

    def _endpoint(self, url: str):
        parsed = urllib.parse.urlsplit(url)
        if parsed.scheme not in {"http", "https"} or not parsed.hostname or parsed.username is not None:
            raise ProviderError()
        port = parsed.port or (443 if parsed.scheme == "https" else 80)
        local = parsed.hostname in {"localhost", "127.0.0.1", "::1"}
        if parsed.scheme == "http" and not local:
            raise ProviderError()
        proxy = "" if local else wox_proxy(self.db_path)
        if not local and not proxy and not urllib.request.proxy_bypass(parsed.hostname):
            proxy = urllib.request.getproxies().get(parsed.scheme, "")
        origin = (parsed.scheme, parsed.hostname, port, proxy)
        path = urllib.parse.urlunsplit(("", "", parsed.path or "/", parsed.query, ""))
        return origin, path

    def _take_idle(self, origin: tuple) -> http.client.HTTPConnection | None:
        now = time.monotonic()
        with self._lock:
            if self._closed:
                raise NetworkError()
            idle = self._idle.pop(origin, [])
            fresh = []
            for conn, used in idle:
                if now - used < self.IDLE_SECONDS and conn.sock is not None:
                    fresh.append((conn, used))
                else:
                    conn.close()
            conn = fresh.pop()[0] if fresh else None
            if fresh:
                self._idle[origin] = fresh
            return conn

    def _release(self, origin: tuple, conn: http.client.HTTPConnection) -> None:
        with self._lock:
            if not self._closed and conn.sock is not None:
                idle = self._idle.setdefault(origin, [])
                if len(idle) < self.MAX_IDLE_PER_ORIGIN:
                    idle.append((conn, time.monotonic()))
                    return
        conn.close()

    def _new_connection(self, origin: tuple, timeout: float) -> http.client.HTTPConnection:
        scheme, host, port, proxy = origin
        address, address_port = host, port
        if proxy:
            parsed_proxy = urllib.parse.urlsplit(proxy if "://" in proxy else "http://" + proxy)
            if parsed_proxy.scheme != "http" or not parsed_proxy.hostname:
                raise NetworkError()
            address, address_port = parsed_proxy.hostname, parsed_proxy.port or 80
        if scheme == "https":
            conn = http.client.HTTPSConnection(address, address_port, timeout=timeout, context=self.context)
            if proxy:
                conn.set_tunnel(host, port, headers=self._proxy_headers(proxy))
            return conn
        return http.client.HTTPConnection(address, address_port, timeout=timeout)

    @staticmethod
    def _proxy_headers(proxy: str) -> dict[str, str]:
        parsed = urllib.parse.urlsplit(proxy if "://" in proxy else "http://" + proxy)
        if parsed.username is None:
            return {}
        credentials = f"{urllib.parse.unquote(parsed.username)}:{urllib.parse.unquote(parsed.password or '')}"
        token = base64.b64encode(credentials.encode()).decode("ascii")
        return {"Proxy-Authorization": f"Basic {token}"}

    @staticmethod
    def _remaining(deadline: float) -> float:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError_()
        return remaining

    def post(self, url: str, api_key: str, payload: dict, deadline: float) -> tuple[int, str | None, bytes]:
        try:
            origin, path = self._endpoint(url)
            scheme, host, port, proxy = origin
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            headers = {
                "Authorization": f"Bearer {api_key}", "Content-Type": "application/json",
                "Accept": "application/json", "User-Agent": "Wox-DecisionRouter/2.1.0",
                "Connection": "keep-alive",
            }
            if scheme == "http" and proxy:
                authority = f"[{host}]" if ":" in host else host
                path = f"http://{authority}:{port}{path}"
                headers.update(self._proxy_headers(proxy))
            self._remaining(deadline)
            pooled = self._take_idle(origin)
            for attempt in range(2):
                reused = attempt == 0 and pooled is not None
                conn = pooled if reused else self._new_connection(origin, self._remaining(deadline))
                reusable = False
                try:
                    self._remaining(deadline)
                    if conn.sock is None:
                        conn.connect()
                    conn.sock.settimeout(self._remaining(deadline))
                    conn.request("POST", path, body, headers)
                    conn.sock.settimeout(self._remaining(deadline))
                    with conn.getresponse() as response:
                        chunks = bytearray()
                        while True:
                            # HTTPConnection may detach the socket from the connection on Connection: close.
                            if conn.sock is not None:
                                conn.sock.settimeout(self._remaining(deadline))
                            else:
                                self._remaining(deadline)
                            chunk = response.read1(65536)
                            if not chunk:
                                break
                            chunks.extend(chunk)
                            if len(chunks) > 2 * 1024 * 1024:
                                raise SchemaError()
                        if response.length:
                            raise NetworkError()
                        self._remaining(deadline)
                        connection = response.headers.get("Connection", "")
                        reusable = not response.will_close and "close" not in {
                            token.strip().lower() for token in connection.split(",")
                        }
                        return response.status, response.getheader("Retry-After"), bytes(chunks)
                except (http.client.BadStatusLine, BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
                    if not reused:
                        raise
                finally:
                    if reusable:
                        self._release(origin, conn)
                    else:
                        conn.close()
        except TimeoutError:
            raise TimeoutError_() from None
        except (http.client.HTTPException, OSError, ValueError, UnicodeError):
            raise NetworkError() from None
        raise NetworkError()

    def prewarm(self, urls: list[str]) -> None:
        warmed = set()
        for url in urls:
            conn = None
            try:
                origin, _ = self._endpoint(url)
                if origin in warmed:
                    continue
                warmed.add(origin)
                conn = self._take_idle(origin)
                if conn is None:
                    conn = self._new_connection(origin, 3.0)
                    conn.connect()
                self._release(origin, conn)
            except (DecisionRouterError, http.client.HTTPException, OSError, ValueError):
                if conn is not None:
                    conn.close()

    def close_all(self) -> None:
        with self._lock:
            self._closed = True
            for idle in self._idle.values():
                for conn, _ in idle:
                    conn.close()
            self._idle.clear()


PARAM_INSTRUCTIONS = (
    "Extract the shortest concrete search keyword, filename or type, app, region, conversion, or expression. "
    "Omit launcher names, filler, dates, and generic words. Return not found for a standalone action. "
    "Examples: '找一下昨天下载的PDF' -> 'PDF'; '找一下之前收藏的VPS网站' -> 'VPS'; "
    "'切一下代理节点到日本' -> '日本'; '100美元等于多少人民币' -> '100 USD to CNY'; "
    "'找刚才复制的' -> not found; '截个图' -> not found."
)
PARAM_QUESTION = {"type": "text", "instructions": PARAM_INSTRUCTIONS}
NEEDS_PARAM_QUESTION = {
    "type": "noul",
    "instructions": "Does this request contain a specific search keyword, entity, file type, region, or expression?",
    "criteria": {
        "true": "Contains a concrete keyword, name, file type, region, or math expression (e.g. VPS, PDF, WeChat, 日本, 128*365)",
        "false": "Standalone action or browse-recent only with no specific keyword (e.g. 截个图, 找刚才复制的, 最近收藏)",
    },
}


def read_param(body: Any, request: DecisionRequest) -> tuple[str, float]:
    answer = mapping(mapping(mapping(body).get("answers")).get("query_param"))
    param = string(answer.get("text")) or string(answer.get("value"))
    found = number(answer.get("found"), 1.0 if param else 0.0, 0.0, 1.0)
    if found < 0.25 or param.casefold() in {"not found", "none", "n/a"}:
        param = ""
    return request.redact(param), found


def read_usage(body: Any, request: DecisionRequest) -> dict:
    return {key: value for key, value in mapping(mapping(body).get("usage")).items()
            if isinstance(value, (int, float)) and request.redact(key) == key}


def apply_parameter(candidates: list[RouteCandidate], param: str) -> list[RouteCandidate]:
    result = []
    for candidate in candidates:
        cleaned = clean_extracted_param(param, candidate.plugin)
        result.append(replace(candidate, extracted_query=cleaned,
                              target_query=candidate.plugin.build_target_query(cleaned, candidate.preferred_trigger)))
    return result


def provider_choices(catalog: PluginCatalogSnapshot, limit: int) -> dict[str, PluginDescriptor]:
    selected = list(catalog.by_choice_key.items())[:limit]
    # Keep generic global choices after scoped choices, so hints from a global
    # plugin do not precede the dedicated plugin they describe.
    return dict(sorted(selected, key=lambda item: (item[1].primary_trigger == "*", not item[1].is_system)))


class LiquidDecisionProvider:
    name = "liquid"

    def __init__(self, client: KeepAliveHTTPClient) -> None:
        self.client = client

    @staticmethod
    def choice_question(request: DecisionRequest, choices: dict[str, PluginDescriptor]) -> dict:
        criteria = {key: request.redact(plugin.build_criteria_text()) for key, plugin in choices.items()}
        criteria["none"] = "No installed plugin matches this request"
        return {"type": "choice", "instructions": "Select the best installed Wox plugin, or 'none' if no plugin matches.",
                "criteria": criteria}

    async def decide(self, request: DecisionRequest, *, timeout_sec: float) -> DecisionResult:
        start = time.monotonic()
        choices = provider_choices(request.catalog, 254)
        questions = {"target_plugin": self.choice_question(request, choices), "query_param": PARAM_QUESTION}
        body, degraded = await self._run(request, request.base_url, request.api_key, request.model,
                                         questions, timeout_sec, allow_choice_retry=True)
        return self._parse(request, choices, body, degraded, (time.monotonic() - start) * 1000)

    async def decide_param_only(self, request: DecisionRequest, *, timeout_sec: float) -> tuple[str, float, float, dict]:
        start = time.monotonic()
        body, _ = await self._run(request, request.base_url, request.api_key, request.liquid_param_model or request.model,
                                  {"query_param": PARAM_QUESTION}, timeout_sec)
        answer = mapping(mapping(body).get("answers")).get("query_param")
        if not isinstance(answer, dict):
            raise SchemaError()
        param, found = read_param(body, request)
        return param, found, (time.monotonic() - start) * 1000, read_usage(body, request)

    async def _run(self, request: DecisionRequest, url: str, key: str, model: str, questions: dict,
                   timeout_sec: float, *, allow_choice_retry: bool = False) -> tuple[dict, bool]:
        deadline = time.monotonic() + timeout_sec
        state = request.raw_query
        context_prompt = request.query_context.prompt() if request.share_context else ""
        if context_prompt:
            state += f"\n[Context] {context_prompt}"
        payload = {"model": request.redact(model), "state": request.redact(state), "questions": questions}

        def post() -> tuple[dict, bool]:
            degraded = False
            while True:
                status, retry, data = self.client.post(url, key, payload, deadline)
                if status in (401, 403):
                    raise AuthError()
                if status == 429:
                    raise RateLimitError(retry_after_seconds(retry))
                if status in (400, 422) and allow_choice_retry and not degraded:
                    message = data[:16384].decode("utf-8", errors="replace")
                    if re.search(r"\btext\b|unsupported.{0,30}question.{0,10}type|query_param", message, re.I):
                        del questions["query_param"]
                        degraded = True
                        continue
                if not 200 <= status < 300:
                    raise ProviderError(status)
                try:
                    body = json.loads(data)
                except (ValueError, UnicodeError, RecursionError):
                    raise SchemaError() from None
                if not isinstance(body, dict):
                    raise SchemaError()
                return body, degraded

        try:
            return await asyncio.wait_for(asyncio.to_thread(post), timeout_sec)
        except TimeoutError:
            raise TimeoutError_() from None

    def _parse(self, request: DecisionRequest, choices: dict[str, PluginDescriptor],
               body: Any, degraded: bool, latency: float, *, needs_param: float | None = None) -> DecisionResult:
        data = mapping(body)
        answers = mapping(data.get("answers"))
        target = mapping(answers.get("target_plugin"))
        choice = string(target.get("choice"))
        probabilities = {}
        for key, value in mapping(target.get("probabilities")).items():
            probability = number(value, -1.0, float("-inf"), float("inf"))
            if (key in choices or key == "none") and 0.0 <= probability <= 1.0:
                probabilities[key] = probability
        confidence = number(target.get("confidence"), probabilities.get(choice, 0.0), 0.0, 1.0)
        if choice in choices or choice == "none":
            probabilities.setdefault(choice, confidence)
        if not probabilities:
            raise SchemaError()
        if choice not in probabilities:
            choice = max(probabilities, key=probabilities.__getitem__)
            confidence = number(target.get("confidence"), probabilities[choice], 0.0, 1.0)

        ranked = sorted(((k, p) for k, p in probabilities.items() if k in choices),
                        key=lambda item: (-item[1], item[0]))
        param, found = read_param(body, request)
        top_plugin = choices[ranked[0][0]] if ranked else None
        if self.name == "subq":
            param = local_parameter(request.raw_query, top_plugin) if needs_param is not None and needs_param >= 0.40 else ""
            found = needs_param or 0.0
        elif not param and (degraded or not isinstance(answers.get("query_param"), dict)):
            param = local_parameter(request.raw_query, top_plugin)
        param = request.redact(param)
        candidates = [
            RouteCandidate(choices[key], prob, "", "", self.name)
            for key, prob in ranked
        ]
        candidates = apply_parameter(candidates, param)
        usage = read_usage(body, request)
        return DecisionResult(
            candidates, param, found, confidence, self.name, request.model, latency,
            degraded_note="choice-only fallback" if degraded else "", usage=usage, none_won=choice == "none",
            none_prob=probabilities.get("none", 0.0), needs_param_prob=needs_param,
        )


class SubQDecisionProvider(LiquidDecisionProvider):
    name = "subq"

    async def decide(self, request: DecisionRequest, *, timeout_sec: float) -> DecisionResult:
        start = time.monotonic()
        choices = provider_choices(request.catalog, 2499)
        questions = {"target_plugin": self.choice_question(request, choices), "needs_param": NEEDS_PARAM_QUESTION}
        body, _ = await self._run(request, request.subq_base_url, request.subq_api_key, request.subq_model,
                                  questions, timeout_sec)
        answer = mapping(mapping(body.get("answers")).get("needs_param"))
        probability = number(answer.get("noul"), -1.0, -1.0, 1.0)
        if probability < 0:
            raise SchemaError()
        return self._parse(replace(request, model=request.subq_model), choices, body, False,
                           (time.monotonic() - start) * 1000, needs_param=probability)


    async def score_items(self, request: DecisionRequest, items: list[str], *, timeout_sec: float) -> dict[int, float]:
        if not request.subq_api_key or not items or timeout_sec <= 0:
            return {}
        questions = {
            f"q_{index}": {
                "type": "score",
                "instructions": "How useful is this candidate for the user's request? Candidate: " + request.redact(item[:320]),
                "criteria": ["Unrelated", "Partially useful", "Directly answers the request"],
            } for index, item in enumerate(items[:12])
        }
        try:
            body, _ = await self._run(request, request.subq_base_url, request.subq_api_key, request.subq_model,
                                      questions, timeout_sec)
        except DecisionRouterError:
            return {}
        answers = mapping(body.get("answers"))
        scores = {}
        for index in range(min(12, len(items))):
            answer = mapping(answers.get(f"q_{index}"))
            raw = answer.get("score", answer.get("value"))
            if isinstance(raw, bool) or not isinstance(raw, (int, float)) or not 0 <= raw <= 100:
                continue
            legend = mapping(answer.get("legend"))
            levels = [int(key) for key in legend if isinstance(key, str) and key.isascii() and key.isdigit() and len(key) <= 3]
            if levels and max(levels) > 0:
                if raw <= max(levels):
                    scores[index] = raw / max(levels)
            else:
                scores[index] = raw if raw <= 1 else raw / 100
        return scores


# IDs from Wox v2.5.1 common/plugin_ids.go. Live core metadata supplies the triggers.
SYSTEM_PLUGINS = {
    "ea2b6859-14bc-4c89-9c88-627da7379141": ("App Launcher", "Find and launch installed applications"),
    "979d6363-025a-4f51-88d3-0b04e9dc56bf": ("File Search", "Find local files, PDFs and directories"),
    "5f815d98-27f5-488d-a756-c317ea39935b": ("Clipboard", "Search clipboard history and favorites"),
    "8f68a760-86a0-46a9-b331-58dcaf091daa": ("Browser", "Find open browser tabs and browsing history"),
    "95d041d3-be7e-4b20-8517-88dda2db280b": ("Browser Bookmark", "Search browser bookmarks"),
    "bd723c38-f28d-4152-8621-76fd21d6456e": ("Calculator", "Evaluate arithmetic and math expressions"),
    "a48dc5f0-dab9-4112-b883-b68129d6782b": ("Converter", "Convert units and currencies"),
    WEB_SEARCH_ID: ("Web Search", "Search the web using configured search engines"),
    "8a4b5c6d-7e8f-9a0b-1c2d-3e4f5a6b7c8d": ("Shell", "Prepare a command in the configured shell"),
    "527ba64f-c8f5-4fc7-bb98-306f79d27f32": ("Folder", "Browse directories and their contents"),
    "6cde8bec-3f19-44f6-8a8b-d3ba3712d04e": ("QuickJump", "Jump to saved apps, folders and shortcuts"),
    "4d8b0a4e-1fd5-4d96-9c51-6d64793683fa": ("Notes", "Find and manage Wox notes"),
    "b7d9f8e0-5dcf-4b0d-99dd-1fa8c3ac3800": ("Snippets", "Find and paste reusable text snippets"),
    "a5c7d25d-7a3b-4c45-8bd4-6e2d2c2f9e3a": ("Emoji", "Find and copy emoji"),
    "5e6e7d7a-6af7-4bf0-8f64-2c4b76a2fb36": ("Color", "Find colors, convert color values and pick colors"),
    "78fc701b-a87e-4d5f-a7f2-13cbad9f7d1d": ("Screenshot", "Capture the screen or a region"),
    "b8f3d4e5-6c7a-4b9c-8d1e-2f3a4b5c6d7e": ("Media Player", "Play, pause or skip media"),
    "5b7d9f22-4d87-4c0f-a2c1-8e2b50c8bca0": ("Window Manager", "Resize, move or arrange windows"),
    "227f7d64-df08-4e35-ad05-98a26d540d06": ("System", "Find operating system commands and settings"),
    "58a59382-8b3a-48c2-89ac-0a9a0e12e03f": ("Theme", "Find and change Wox themes"),
    "1af58721-6c97-4901-b291-620daf08d9c9": ("URL", "Open an address or website by URL"),
    "fa51ecc4-e491-4e4b-b1f3-70df8a3966d8": ("Query History", "Recall previous Wox queries"),
    "a9cfd85a-6e53-415c-9d44-68777aa6323d": ("AI Chat", "Ask questions in Wox AI Chat"),
    "c9910664-1c28-47ae-bad6-e7332a02d471": ("AI Command", "Find configured AI commands"),
    "e2c5f005-6c73-43c8-bc53-ab04def265b2": ("WPM", "Find and manage Wox store plugins"),
}
INTERNAL_PLUGINS = {
    "1aee0f80-2bcd-489a-a2c6-81f9f2e54cad",  # Plugin Installer
    "3644c342-9033-44b7-8db6-246088681917",  # Attention
    "0feebaec-1a66-45af-9856-566343518638",  # Backup
    "8867b6af-dc86-45d5-bcc3-32966adcee27",  # Cloud Sync
    "3e7444df-e8d1-44bc-91d3-12a070efb458",  # Doctor
    "b7f6f0f3-9d18-4f17-b74d-f28d19b1b541",  # Feedback
    "e3ad9f18-fbbe-4f22-8c1b-8274c751f6e6",  # Glance
    "0c8f1d9e-4f7a-4c0f-8b7f-2efb6d0b12a4",  # Hotkey Overview
    "38564bf0-75ad-4b3e-8afe-a0e0a287c42e",  # Indicator
    "7e17292d-9539-4ed6-b2da-44cb7c585be7",  # Menus
    "d9e557ed-89bd-4b8b-bd64-2a7632cf3483",  # Selection
    "2a9e9f06-6ff1-49c9-9f75-9db7f7a0b7b7",  # Update
    "8a81b2cd-0d43-4085-a7e6-05806a309e5a",  # Wox Memory
}
LOCAL_SOURCES = {"installed", "single-file", "script", "flow-jsonrpc"}


def read_metadata(path: Path, inline: bool = False) -> dict:
    try:
        if not inline:
            return mapping(json.loads(path.read_text(encoding="utf-8-sig")))
        lines = []
        with path.open(encoding="utf-8-sig") as stream:
            for line in stream:
                line = line.strip()
                if not lines and line.startswith("#!"):
                    continue
                if line.startswith(("# ", "// ")):
                    lines.append(line.partition(" ")[2])
                elif line in {"#", "//"}:
                    lines.append("")
                else:
                    break
        return mapping(json.loads("\n".join(lines)))
    except (OSError, UnicodeError, ValueError, RecursionError):
        return {}


def metadata_icon(value: Any, directory: Path) -> WoxImage | None:
    if isinstance(value, dict):
        return WoxImage.from_dict(value)
    value = string(value)
    if not value:
        return None
    factories = {
        "svg": WoxImage.new_svg, "emoji": WoxImage.new_emoji, "base64": WoxImage.new_base64,
        "url": WoxImage.new_url, "theme": WoxImage.new_theme,
    }
    kind, _, data = value.partition(":")
    if kind in factories:
        return factories[kind](data)
    if kind in {"https", "http"}:
        return WoxImage.new_url(value)
    path = Path(data if kind in {"relative", "absolute"} else value)
    return WoxImage.new_absolute(str(directory / path))


def descriptor_from_metadata(path: Path, data: dict, source: str) -> PluginDescriptor | None:
    plugin_id = string(data.get("Id") or data.get("ID")).casefold()
    if not plugin_id or plugin_id == PLUGIN_ID:
        return None
    translations = mapping(data.get("I18n"))

    def resolve(value: Any) -> str:
        value = string(value)
        if not value.startswith("i18n:"):
            return value
        key = value[5:]
        for locale in ("zh_CN", "en_US"):
            text = string(mapping(translations.get(locale)).get(key))
            if text:
                return text
        return ""

    keywords = sequence(data.get("TriggerKeywords") or data.get("ActionKeywords"))
    if not keywords:
        keywords = [data.get("ActionKeyword")]
    commands = []
    for command in sequence(data.get("Commands")):
        command = mapping(command)
        name = string(command.get("Command"))
        if name:
            commands.append(PluginCommandInfo(
                name, resolve(command.get("Description")), unique_strings(sequence(command.get("Aliases")))
            ))
    return PluginDescriptor(
        plugin_id, resolve(data.get("Name")) or path.stem, resolve(data.get("Description")),
        trigger_keywords=unique_strings(keywords), commands=commands,
        icon=metadata_icon(data.get("Icon") or data.get("IcoPath"), path.parent),
        is_system=plugin_id in SYSTEM_PLUGINS, source=source,
    )


def scan_local_plugins(root: Path) -> dict[str, PluginDescriptor]:
    found = {}
    locations = (
        ("installed", root.glob("*/plugin.json"), False),
        ("single-file", (p for p in (root / "single-file").glob("*")
                         if p.suffix.lower() in {".py", ".js", ".ts"}), True),
        ("script", (root / "scripts").glob("*"), True),
        ("flow-jsonrpc", (root / "flow-jsonrpc").rglob("plugin.json"), False),
    )
    for source, paths, inline in locations:
        for path in sorted(paths):
            if not path.is_file():
                continue
            data = read_metadata(path, inline)
            if source == "script" and data and not (data.get("Id") or data.get("ID")):
                data["Id"] = path.stem
            descriptor = descriptor_from_metadata(path, data, source)
            if descriptor:
                found.setdefault(descriptor.plugin_id, descriptor)
    return found


def read_web_searches(db_path: Path) -> dict[str, str]:
    rows = read_db(db_path, "SELECT value FROM plugin_settings WHERE plugin_id = ? AND key = ?",
                   (WEB_SEARCH_ID, "webSearches"))
    if not rows:
        return {}
    try:
        searches = sequence(json.loads(rows[0][0]))
    except (TypeError, ValueError, RecursionError):
        return {}
    engines = {}
    for item in searches:
        item = mapping(item)
        keyword = string(item.get("Keyword") or item.get("keyword"))
        if not keyword or keyword == "*" or enabled(item.get("Disabled", item.get("disabled"))):
            continue
        if ("Enabled" in item or "enabled" in item) and not enabled(item.get("Enabled", item.get("enabled"))):
            continue
        title = string(item.get("Title") or item.get("title"))
        title = re.sub(r"\{[^}]*\}", "", title).strip()
        engines[keyword] = re.sub(r"^Search\s+(.+?)\s+for$", r"\1", title, flags=re.IGNORECASE)
    return engines


def directory_signature(root: Path, db_path: Path) -> tuple:
    watched = {root, root / "single-file", root / "scripts", root / "flow-jsonrpc",
               db_path, db_path.with_name(db_path.name + "-wal")}
    watched.update(p for p in root.glob("*") if p.is_dir())
    watched.update((root / "flow-jsonrpc").rglob("plugin.json"))
    watched.update(root.glob("*/plugin.json"))
    for folder in (root / "single-file", root / "scripts"):
        watched.update(folder.glob("*"))

    def mtime(path: Path) -> int:
        try:
            return path.stat().st_mtime_ns
        except OSError:
            return 0

    return tuple((path, mtime(path)) for path in sorted(watched))


class PluginCatalogService:
    def __init__(self, api: PublicAPI, tools: PluginToolOrchestrator, data_dir: Path | None = None) -> None:
        self.api = api
        self.tools = tools
        self.data_dir = data_dir if data_dir is not None else user_data_directory()
        self.db_path = self.data_dir / "wox.db"
        self.root = self.data_dir / "plugins"
        self.snapshot: PluginCatalogSnapshot | None = None
        self._signature: tuple = ()
        self._last_stat_at = 0.0
        self._filters: tuple = ()
        self._build_task: asyncio.Task | None = None
        self._tasks: set[asyncio.Task] = set()
        self._generation = 0

    def invalidate(self) -> None:
        self.snapshot = None
        self._last_stat_at = 0.0
        self._build_task = None
        self._generation += 1

    async def close(self) -> None:
        self.invalidate()
        tasks = tuple(self._tasks)
        for task in tasks:
            task.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)

    async def get(self, ctx: Context, config: RouterConfig) -> PluginCatalogSnapshot:
        filters = (config.include_system_plugins, frozenset(config.excluded_plugins),
                   frozenset(config.custom_trigger_keywords))
        if filters != self._filters:
            self.invalidate()
            self._filters = filters
        if self._build_task is not None:
            return await asyncio.shield(self._build_task)
        now = time.monotonic()
        if (self.snapshot is not None and now - self._last_stat_at < 15.0
                and now - self.snapshot.built_at < CATALOG_TTL):
            return self.snapshot
        generation = self._generation
        signature = await asyncio.to_thread(directory_signature, self.root, self.db_path)
        if generation != self._generation:
            if filters != self._filters:
                return await self._build(ctx, config)
            return await self.get(ctx, config)
        self._last_stat_at = time.monotonic()
        if self._build_task is not None:
            return await asyncio.shield(self._build_task)
        if (self.snapshot and time.monotonic() - self.snapshot.built_at < CATALOG_TTL
                and signature == self._signature and filters == self._filters):
            return self.snapshot
        task = asyncio.create_task(self._build(ctx, config))
        self._build_task = task
        self._tasks.add(task)

        def complete(done: asyncio.Task) -> None:
            self._tasks.discard(done)
            failure = not done.cancelled() and done.exception()
            if done is not self._build_task:
                return
            self._build_task = None
            if not done.cancelled() and failure is None:
                self.snapshot = done.result()
                self._signature = signature

        task.add_done_callback(complete)
        return await asyncio.shield(task)

    def _discover_local(self) -> tuple[dict[str, PluginDescriptor], dict[str, str]]:
        found = scan_local_plugins(self.root)
        for plugin_id, in read_db(self.db_path, "SELECT DISTINCT plugin_id FROM plugin_settings"):
            plugin_id = string(plugin_id).casefold()
            if plugin_id:
                found.setdefault(plugin_id, PluginDescriptor(plugin_id, plugin_id, source="settings"))
        return found, read_web_searches(self.db_path)

    async def _get_live_info(self, ctx: Context, plugin_id: str) -> GetPluginInfoResult | None:
        if not hasattr(self.api, "get_plugin_info"):
            return None
        return await asyncio.wait_for(
            self.api.get_plugin_info(ctx, GetPluginInfoOption(plugin_id=plugin_id)), timeout=2.0
        )

    async def _build(self, ctx: Context, config: RouterConfig) -> PluginCatalogSnapshot:
        local, tool_result = await asyncio.gather(
            asyncio.to_thread(self._discover_local),
            asyncio.wait_for(self.tools.list_tools(ctx), timeout=2.0),
            return_exceptions=True,
        )
        found, engines = local if isinstance(local, tuple) else ({}, {})
        if config.include_system_plugins:
            for pid, (name, description) in SYSTEM_PLUGINS.items():
                if pid not in found or found[pid].source == "settings":
                    found[pid] = PluginDescriptor(pid, name, description, is_system=True, source="system")
        for item in getattr(tool_result, "tools", []):
            pid = string(item.plugin_id).casefold()
            if not pid:
                continue
            descriptor = found.setdefault(pid, PluginDescriptor(pid, item.plugin_name, source="tools"))
            if descriptor.name == pid and item.plugin_name:
                descriptor.name = item.plugin_name
            tool = item.tool
            descriptor.tools.append({
                "name": tool.name, "description": tool.description,
                "input_schema": tool.input_schema, "output_schema": tool.output_schema,
                "annotations": tool_annotations(getattr(tool, "annotations", None)),
            })
        for pid in {PLUGIN_ID} | INTERNAL_PLUGINS | (set(SYSTEM_PLUGINS) if not config.include_system_plugins else set()):
            found.pop(pid, None)

        infos = await asyncio.gather(
            *(self._get_live_info(ctx, pid) for pid in found), return_exceptions=True
        )
        verified = []
        router_triggers = BUILTIN_TRIGGERS | set(config.custom_trigger_keywords)
        for descriptor, info in zip(found.values(), infos, strict=True):
            if isinstance(info, Exception) or info is None:
                if descriptor.source not in LOCAL_SOURCES:
                    continue
                # Do not override a definitive negative response from the core.
            else:
                if not getattr(info, "installed", False) or not getattr(info, "enabled", False):
                    continue
                descriptor.name = string(info.name) or descriptor.name
                descriptor.icon = info.icon
                descriptor.trigger_keywords = unique_strings(info.trigger_keywords or [])
            triggers = descriptor.trigger_keywords
            names = [descriptor.plugin_id, descriptor.name, *triggers]
            if config.excluded_plugins.intersection(name.casefold() for name in names):
                continue
            descriptor.trigger_keywords = [t for t in triggers if t.casefold() not in router_triggers]
            if not descriptor.trigger_keywords:
                continue
            descriptor.primary_trigger = next(
                (trigger for trigger in descriptor.trigger_keywords if trigger != "*"), "*"
            )
            if descriptor.plugin_id == WEB_SEARCH_ID:
                descriptor.search_engines = {k: v for k, v in engines.items() if k in descriptor.trigger_keywords}
                descriptor.extra_hints.extend(f"{key} ({title})" for key, title in engines.items()
                                              if key.casefold() not in router_triggers)
            verified.append(descriptor)

        plugins = sorted(verified, key=lambda p: (p.is_system, p.primary_trigger == "*", p.name.casefold(), p.plugin_id))
        by_id = {p.plugin_id: p for p in plugins}
        choice_keys = {f"p_{index}": plugin for index, plugin in enumerate(plugins)}
        fingerprint = digest(json.dumps([
            (pid, p.trigger_keywords, p.name, p.build_criteria_text(), p.search_engines)
            for pid, p in sorted(by_id.items())
        ], ensure_ascii=False, sort_keys=True))
        return PluginCatalogSnapshot(
            plugins, by_id, choice_keys, fingerprint, time.monotonic(), dict(Counter(p.source for p in plugins))
        )



FILLER = re.compile(
    r"^(?:(?:帮我(?:找一下|查一下|搜索|打开|查找|找|查)|找一下|搜一下|查一下|切换到|切到|切换|搜索|打开|查找|看看|查看|显示|启动|进入|帮我)"
    r"|(?:please\s+find|please|search\s+for|look\s+up|switch\s+to|find|open|search)(?=\W|$))[\s:：,，]*",
    re.IGNORECASE,
)


def mentions(query: str, term: str) -> bool:
    if not term or term == "*":
        return False
    if term.isascii():
        return re.search(r"(?<![a-z0-9_])" + re.escape(term.casefold()) + r"(?![a-z0-9_])",
                         query.casefold()) is not None
    return term.casefold() in query.casefold()


def strip_trigger_prefix(param: str, trigger: str) -> str:
    first, *rest = param.split(maxsplit=1)
    return (rest[0] if rest else "") if first.casefold() == trigger.casefold() else param


def extract_fallback_param(raw_query: str, plugin: PluginDescriptor | None = None) -> str:
    text = normalized(raw_query)
    while match := FILLER.match(text):
        text = text[match.end():]
    if plugin and text:
        for trigger in plugin.trigger_keywords:
            if trigger != "*":
                text = strip_trigger_prefix(text, trigger)
                if not text:
                    break
    return text.strip()


GENERIC_LABELS = {"system", "url", "color", "theme", "notes", "folder", "emoji", "browser", "clipboard"}
GENERIC_SUFFIX = re.compile(r"(?:的)?(?:笔记|窗口|网站|书签|节点|文件|链接|网页)$")
PLUGIN_SUFFIX = re.compile(r"\.(?:io|app|ai|com|net|org|exe)$", re.I)
BROWSE_COMMANDS = {"recent", "unsorted", "sync"}
BROWSE_QUERY = re.compile(
    r"^(?:(?:看看|查看|显示|打开|找一下)?(?:最近|最新|未分类|全部)?(?:收藏|书签|剪贴板|历史|笔记|书签记录)(?:的(?:书签|收藏|链接|笔记)?)?|"
    r"同步[^，。；!?？]*书签|(?:show|list|open)?\s*(?:recent|latest|unsorted)\s*(?:bookmarks|history|notes|clipboard)|"
    r"sync(?:\s+my)?\s+bookmarks)$", re.I
)


def plugin_names(plugin: PluginDescriptor) -> list[str]:
    stem = PLUGIN_SUFFIX.sub("", plugin.name)
    return [plugin.name, stem] if stem != plugin.name and len(stem) >= 4 else [plugin.name]


def plugin_mentioned(query: str, plugin: PluginDescriptor) -> bool:
    return any(mentions(query, name) for name in plugin_names(plugin))


def clean_extracted_param(param: str, plugin: PluginDescriptor | None) -> str:
    text = param.strip()
    if not text or is_url(text) or FILE_PATH.match(text):
        return text
    if plugin is not None:
        names = set(unique_strings([*plugin_names(plugin), *plugin.trigger_keywords])) - {"*"}
        if names:
            names_pattern = "|".join(re.escape(name) for name in sorted(names, key=lambda name: (-len(name), name)))
            target = rf"(?:{names_pattern})(?![a-zA-Z0-9_])"
            lead = (
                r"(?:(?:打开|启动|进入)\s*|(?:open|launch)\s+)?"
                r"(?:(?:(?:之前|刚才|之前在)?(?:记在|写在|存在|保存在)|在|用)\s*|(?:in|using)\s+)?"
            )
            connector = (
                r"(?:\s*(?:里面的|里(?:面)?(?:的)?|中(?:的)?|的|内|上(?:的)?)\s*(?:搜索|查找|搜|找)?\s*"
                r"|\s+(?:(?:search(?:\s+for)?|for)\s+)?|\s*[:：]\s*)"
            )
            if re.fullmatch(lead + target + r"\s*[。.!！?？]?", text, re.I):
                return ""
            start = re.match(lead + target + connector, text, re.I)
            if start and text[start.end():].strip():
                text = text[start.end():].strip()
            else:
                trailing = re.search(rf"(?:\s+(?:(?:in|on|using|via)\s+)?|\s*(?:在|用)\s*){target}(?:里|中|内)?$", text, re.I)
                if trailing and text[:trailing.start()].strip():
                    text = text[:trailing.start()].strip()
    if is_url(text) or FILE_PATH.match(text):
        return text
    shortened = GENERIC_SUFFIX.sub("", text).strip()
    return shortened or text


CONVERTER_UNITS = {
    "美元": "USD", "人民币": "CNY", "元": "CNY", "块": "CNY", "欧元": "EUR",
    "英镑": "GBP", "日元": "JPY", "港币": "HKD", "韩元": "KRW", "公里": "km",
    "千米": "km", "英里": "mile", "米": "m", "千克": "kg", "公斤": "kg",
    "磅": "lb", "摄氏度": "C", "华氏度": "F",
}
CONVERTER_TOKEN = "|".join(sorted(CONVERTER_UNITS, key=len, reverse=True)) + r"|[A-Za-z]{1,8}"
CONVERTER_QUERY = re.compile(
    rf"(?P<quantity>[+-]?\d+(?:\.\d+)?)\s*(?P<source>{CONVERTER_TOKEN})\s*"
    rf"(?:等于|换算(?:成|为)?|转(?:换|成|为)?|成|to\b|in\b)\s*(?:多少|几|为|成)?\s*"
    rf"(?P<destination>{CONVERTER_TOKEN})(?![A-Za-z\u3400-\u9fff])", re.I,
)


def normalize_converter_param(param: str, raw_query: str) -> str:
    if re.fullmatch(r"[+-]?\d+(?:\.\d+)?\s+[A-Za-z]+\s+to\s+[A-Za-z]+", param, re.I):
        return param
    for text in (param, raw_query):
        match = CONVERTER_QUERY.search(text)
        if match:
            source, destination = match.group("source", "destination")
            return f"{match['quantity']} {CONVERTER_UNITS.get(source, source)} to {CONVERTER_UNITS.get(destination, destination)}"
    return param


def local_parameter(query: str, plugin: PluginDescriptor | None) -> str:
    text = extract_fallback_param(query)
    reduced = re.sub(r"^(?:昨天|今天|前天|刚才|之前|最近)?(?:下载的|收藏的|复制的|保存的)\s*", "", text)
    return clean_extracted_param(reduced or text, plugin)


def matched_command(query: str, plugin: PluginDescriptor) -> tuple[str, list[str]]:
    if plugin.primary_trigger in {"", "*"}:
        return "", []
    choices = []
    for command in plugin.commands:
        aliases = unique_strings([command.command, *command.aliases])
        for alias in aliases:
            key = alias.casefold()
            if key in {"收藏", "保存", "save", "bookmark"} and (
                re.search(r"(?:收藏|保存)的", query)
                or re.search(r"\b(?:find|search|look up)\b.*\b(?:saved|bookmarked)\b", query, re.I)
            ):
                continue
            if key in {"最近", "recent"} and re.search(
                r"最近的.{0,6}(?:文件|文档|下载|视频)|\brecent\s+(?:files|downloads)\b", query, re.I
            ):
                continue
            if mentions(query, alias):
                choices.append((len(alias), command.command, aliases))
                break
        else:
            # A description can match when the query explicitly names the complete action.
            description = command.description.strip()
            if len(description) >= 4 and mentions(query, description):
                choices.append((len(description), command.command, aliases + [description]))
    if not choices:
        return "", []
    _, command, aliases = max(choices, key=lambda item: item[0])
    return command, aliases


def command_parameter(param: str, aliases: list[str]) -> str:
    for alias in sorted(aliases, key=len, reverse=True):
        match = re.match(re.escape(alias) + r"(?![A-Za-z0-9_])(?:\s*[:：]?\s*)(?:到\s*)?", param, re.I)
        if match and not param[match.end():].startswith("的"):
            return param[match.end():].strip()
    return param


MATH_INTENT = re.compile(r"^(?:算一下|计算|算)\s*[:：]?\s*|^(?:calculate|calc|eval)\b\s*[:：]?\s*", re.I)
SEARCH_CUE = re.compile(r"搜|查|找|\b(?:search|look up)\b", re.I)


def mentioned_engines(query: str, catalog: PluginCatalogSnapshot) -> list[tuple[str, str]]:
    web = catalog.by_id.get(WEB_SEARCH_ID)
    if web is None:
        return []
    return [(keyword, title) for keyword, title in web.search_engines.items()
            if mentions(query, keyword) or mentions(query, title)]


def engine_parameter(text: str, keyword: str, title: str) -> str:
    aliases = "|".join(re.escape(value) for value in sorted(unique_strings([keyword, title]), key=len, reverse=True))
    name = rf"(?:{aliases})(?![A-Za-z0-9_])"
    verb = r"(?:搜索|搜一下|搜|查找|查一下|查|找一下|找)"
    patterns = (
        rf"^(?:在|用|到)?\s*{name}\s*(?:上|里|中)?\s*{verb}\s*(?P<param>.+)$",
        rf"^{verb}\s*(?:在|用)\s*{name}\s*(?:上|里|中)?\s*(?P<param>.+)$",
        rf"^(?:search|look up)\s+(?:on\s+|using\s+)?{name}\s+for\s+(?P<param>.+)$",
        rf"^(?:on|using)\s+{name}\s+(?:search(?:\s+for)?|look up)\s+(?P<param>.+)$",
    )
    for pattern in patterns:
        if match := re.match(pattern, text, re.I):
            return match["param"].strip()
    return ""


class LocalFastRouter:
    @staticmethod
    def _result(plugin: PluginDescriptor, param: str, start: float, *, probability: float = 1.0,
                provider: str = "fast-rule", trigger: str = "", command: str = "", badge: str = "") -> DecisionResult:
        target = plugin.build_target_query(f"{command} {param}".strip() if command else param, trigger)
        candidate = RouteCandidate(plugin, probability, param, target, provider, preferred_trigger=trigger,
                                   context_badge=badge, command_hint=command)
        return DecisionResult([candidate], param, 1.0, probability, provider, "", (time.perf_counter() - start) * 1000)

    @classmethod
    def exact_trigger(cls, parts: list[str], catalog: PluginCatalogSnapshot, config: RouterConfig,
                      start: float) -> DecisionResult | None:
        if len(parts) != 2:
            return None
        token = parts[0].casefold()
        plugin = catalog.exact_triggers.get(token)
        if plugin is None or sensitive(parts[1], config):
            return None
        trigger = next(keyword for keyword in plugin.trigger_keywords if keyword.casefold() == token)
        return cls._result(plugin, parts[1].strip(), start, provider="fast-trigger", trigger=trigger)

    @classmethod
    def route(cls, raw_query: str, catalog: PluginCatalogSnapshot, config: RouterConfig,
              context: QueryContextSnapshot, start: float) -> tuple[DecisionResult | None, PluginDescriptor | None]:
        if context.is_selection or sensitive(raw_query, config):
            return None, None
        text = canonical_text(raw_query)
        if calc := catalog.by_id.get(CALCULATOR_ID):
            if match := MATH_INTENT.match(text):
                expr = text[match.end():].strip().replace("×", "*").replace("÷", "/")
                if MATH.fullmatch(expr) and re.search(r"\d", expr) and re.search(r"[+*/%^\-]", expr):
                    return cls._result(calc, expr, start), None

        engines = mentioned_engines(text, catalog)
        if len(engines) == 1 and SEARCH_CUE.search(text):
            keyword, title = engines[0]
            conflict = any(d.plugin_id != WEB_SEARCH_ID and plugin_mentioned(text, d) for d in catalog.plugins)
            conflict = conflict or any(d.plugin_id != WEB_SEARCH_ID and mentions(text, trigger)
                                       for trigger, d in catalog.exact_triggers.items())
            term = engine_parameter(text, keyword, title)
            if not conflict and term and not COMPLEX_CLAUSE.search(term) and not sensitive(term, config):
                web = catalog.by_id[WEB_SEARCH_ID]
                return cls._result(web, term, start, probability=0.99, trigger=keyword), None
        if engines:
            return None, None

        matches = [d for d in catalog.plugins if d.primary_trigger not in {"", "*"} and len(d.name) >= 3
                   and d.name.casefold() not in GENERIC_LABELS and plugin_mentioned(text, d)]
        if len(matches) != 1:
            return None, None
        plugin = matches[0]
        resolved, badge = context.resolve(plugin)
        if context.cue and not resolved:
            return None, None
        param = resolved if resolved is not None else local_parameter(text, plugin)
        command, aliases = matched_command(text, plugin)
        if plugin.plugin_id == CONVERTER_ID and not badge:
            param = normalize_converter_param(param, text)
        if command and not badge:
            param = command_parameter(param, aliases)
        if sensitive(param, config):
            return None, None
        short_param = len(param) <= 16 and len(param.split()) <= 2 and not COMPLEX_CLAUSE.search(param)
        resolved_url = bool(badge and command and is_url(param) and not COMPLEX_CLAUSE.search(text))
        if short_param or resolved_url:
            return cls._result(plugin, param, start, probability=0.98, command=command, badge=badge), None
        return None, plugin if len(param) > 16 and not badge else None


class SemanticReranker:
    def __init__(self, preferences: PreferenceStore | None = None) -> None:
        self.preferences = preferences

    @staticmethod
    def preferred_search_trigger(query: str, plugin: PluginDescriptor) -> str:
        if plugin.plugin_id != WEB_SEARCH_ID:
            return ""
        matches = [
            (len(title) if mentions(query, title) else 0, keyword)
            for keyword, title in plugin.search_engines.items()
            if mentions(query, keyword) or mentions(query, title)
        ]
        return max(matches)[1] if matches else ""

    @staticmethod
    def context_affinity(plugin: PluginDescriptor, context: QueryContextSnapshot) -> float:
        if context.app_name and mentions(plugin.name, context.app_name):
            return 0.08
        features = {
            "browser": ("bookmark", "web search", "browser", "书签", "网页"),
            "notes": ("notes", "笔记"),
            "editor": ("editor", "code", "snippet", "代码"),
            "chat": ("chat", "clipboard", "聊天", "剪贴板"),
            "explorer": ("file", "folder", "文件"),
            "terminal": ("shell", "terminal", "calculator", "计算"),
        }
        return 0.04 if any(term in plugin.name.casefold() for term in features.get(context.app_family, ())) else 0.0

    def rerank(self, query: str, candidates: list[RouteCandidate], catalog: PluginCatalogSnapshot,
               *, config: RouterConfig | None = None, context: QueryContextSnapshot | None = None,
               scores: dict[str, float] | None = None) -> list[RouteCandidate]:
        context = context or QueryContextSnapshot()
        smart = config is None or config.semantic_rerank
        ranked = []
        candidates = sorted(candidates, key=lambda candidate: -candidate.probability)[:24]
        for candidate in candidates:
            plugin = candidate.plugin
            preferred = self.preferred_search_trigger(query, plugin) or candidate.preferred_trigger
            explicit = bool(preferred) or any(mentions(query, term) for term in (plugin.name, *plugin.trigger_keywords))
            param, badge = context.resolve(plugin)
            if param is None:
                param = candidate.extracted_query
                if preferred and param:
                    param = strip_trigger_prefix(param, preferred)
            if config is not None and sensitive(param, config):
                param, badge = "", ""
            command, aliases = matched_command(query, plugin)
            if candidate.command_hint:
                command = candidate.command_hint
                aliases = next(([command, *c.aliases] for c in plugin.commands if c.command == command), [command])
            if plugin.plugin_id == CONVERTER_ID and not badge:
                param = normalize_converter_param(param, query)
            if command and not badge:
                param = "" if command in BROWSE_COMMANDS and BROWSE_QUERY.fullmatch(canonical_query(query)) else command_parameter(param, aliases)
            target = plugin.build_target_query(f"{command} {param}".strip() if command else param, preferred)
            score = candidate.probability + (0.01 if explicit else 0.0) + (0.035 if smart and command else 0.0)
            if smart:
                affinity = self.context_affinity(plugin, context)
                score += affinity
                peers = close_peer_ids(candidate, candidates)
                if self.preferences:
                    score += self.preferences.total_boost(plugin.plugin_id, peers, query, context.app_family)
                if scores and plugin.plugin_id in scores:
                    score += 0.18 * (scores[plugin.plugin_id] - 0.5)
            ranked.append(replace(candidate, preferred_trigger=preferred, extracted_query=param,
                                  target_query=target, context_badge=badge, rank_score=score))
        return sorted(ranked, key=lambda candidate: -candidate.rank_score)


CalibratedProbabilityReranker = SemanticReranker


WORD = re.compile(r"[a-z0-9][a-z0-9_+-]*|[\u3400-\u9fff]+", re.IGNORECASE)
COMMON_WORDS = {"a", "an", "the", "to", "in", "and", "or", "of", "for", "with", "on", "我", "的", "请"}


def matching_tokens(text: str) -> set[str]:
    tokens = set()
    for part in WORD.findall(text.casefold()):
        if part in COMMON_WORDS:
            continue
        if part.isascii():
            tokens.add(part)
        else:
            tokens.update(part[i:i + 2] for i in range(len(part) - 1))
    return tokens


def local_fallback_candidates(raw_query: str, catalog: PluginCatalogSnapshot, max_results: int) -> list[RouteCandidate]:
    tokens = matching_tokens(raw_query)
    candidates = []
    for plugin in catalog.plugins:
        direct = any(mentions(raw_query, term) for term in [plugin.name, *plugin.trigger_keywords])
        command_text = [item for c in plugin.commands for item in [c.command, c.description, *c.aliases]]
        haystack = matching_tokens(" ".join([
            plugin.name, plugin.description, *command_text, *plugin.extra_hints,
            *(string(t.get("description")) for t in plugin.tools),
        ]))
        overlap = tokens & haystack
        if not direct and not overlap:
            continue
        probability = min(0.68, (0.48 if direct else 0.18) + 0.08 * len(overlap))
        param = extract_fallback_param(raw_query, plugin)
        candidates.append(RouteCandidate(
            plugin, probability, param, plugin.build_target_query(param), "Local keyword match", is_fallback=True,
        ))
    return CalibratedProbabilityReranker().rerank(raw_query, candidates, catalog)[:max_results]


CacheKey = str


def load_json(path: Path | None) -> dict:
    if path is None:
        return {}
    try:
        with path.open(encoding="utf-8") as stream:
            return mapping(json.load(stream))
    except (OSError, ValueError, RecursionError):
        return {}


def save_json(path: Path, data: dict) -> None:
    temporary = None
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, prefix=f".{path.name}.",
                                         encoding="utf-8", delete=False) as stream:
            temporary = Path(stream.name)
            json.dump(data, stream, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
        os.replace(temporary, path)
    except (OSError, ValueError):
        pass
    finally:
        if temporary is not None:
            try:
                temporary.unlink(missing_ok=True)
            except OSError:
                pass


def remove_cache_file(path: Path) -> None:
    try:
        path.unlink(missing_ok=True)
    except OSError:
        pass


def close_peer_ids(selected: RouteCandidate, candidates: list[RouteCandidate]) -> list[str]:
    return [candidate.plugin.plugin_id for candidate in candidates
            if candidate.plugin.plugin_id != selected.plugin.plugin_id
            and abs(candidate.probability - selected.probability) <= 0.15]


class PreferenceStore:
    HALF_LIFE = 30 * 86400
    LIMIT = 4096

    def __init__(self, path: Path | None = None, saved: dict | None = None) -> None:
        self.path = path
        saved = saved or {}
        self.pairs = self._load_rows(saved.get("pairs", {}) if saved.get("version") == 2 else saved)
        self.intents = self._load_rows(saved.get("intents", {}))
        self.contexts = self._load_rows(saved.get("contexts", {}))
        self._lock = asyncio.Lock()

    @property
    def wins(self) -> dict:
        return self.pairs

    @classmethod
    def _load_rows(cls, source: dict) -> OrderedDict:
        rows = OrderedDict()
        now = time.time()
        for key, value in list(mapping(source).items())[-cls.LIMIT:]:
            if not re.fullmatch(r"[a-f0-9]{64}", key):
                continue
            if type(value) is int and 0 < value <= 10000:
                rows[key] = {"w": float(value), "u": 0.0, "ts": now}
            elif isinstance(value, dict):
                rows[key] = {"w": number(value.get("w"), 0.0, 0.0, 10000.0),
                             "u": number(value.get("u"), 0.0, 0.0, 10000.0),
                             "ts": number(value.get("ts"), now, 0.0, now)}
        return rows

    @staticmethod
    def _pair(chosen_id: str, rival_id: str) -> str:
        return digest(json.dumps([chosen_id, rival_id]))

    @staticmethod
    def _signals(query: str) -> list[str]:
        return sorted(matching_tokens(query))[:48]

    @classmethod
    def _decayed(cls, row: dict, now: float) -> tuple[float, float]:
        if not row:
            return 0.0, 0.0
        factor = 0.5 ** (max(0.0, now - row["ts"]) / cls.HALF_LIFE)
        return row["w"] * factor, row["u"] * factor

    def _add(self, table: OrderedDict, key: str, *, win: bool = True) -> None:
        now = time.time()
        wins, losses = self._decayed(table.get(key, {}), now)
        table[key] = {"w": min(10000.0, wins + win), "u": min(10000.0, losses + (not win)), "ts": now}
        table.move_to_end(key)
        while len(table) > self.LIMIT:
            table.popitem(last=False)

    def record_choice(self, chosen_id: str, rival_ids: list[str], query: str = "", app_family: str = "other") -> None:
        for rival_id in set(rival_ids) - {chosen_id}:
            self._add(self.pairs, self._pair(chosen_id, rival_id))
            self._add(self.pairs, self._pair(rival_id, chosen_id), win=False)
        for token in self._signals(query):
            self._add(self.intents, self._pair(token, chosen_id))
        if app_family in APP_FAMILIES:
            self._add(self.contexts, self._pair(app_family, chosen_id))

    def total_boost(self, plugin_id: str, peer_ids: list[str], query: str = "", app_family: str = "other") -> float:
        now = time.time()
        pair_boost = 0.0
        for peer in peer_ids:
            wins, losses = self._decayed(self.pairs.get(self._pair(plugin_id, peer), {}), now)
            legacy_losses, legacy_recorded = self._decayed(self.pairs.get(self._pair(peer, plugin_id), {}), now)
            losses = max(losses, legacy_losses)
            wins = max(wins, legacy_recorded)
            weight = 0.10 * (wins - losses) / (wins + losses + 1)
            if abs(weight) > abs(pair_boost):
                pair_boost = weight
        intent_strength = max((self._decayed(self.intents.get(self._pair(token, plugin_id), {}), now)[0]
                               for token in self._signals(query)), default=0.0)
        context_strength = self._decayed(self.contexts.get(self._pair(app_family, plugin_id), {}), now)[0]
        return max(-0.06, min(0.18, pair_boost + 0.055 * intent_strength / (1 + intent_strength)
                              + 0.025 * context_strength / (1 + context_strength)))

    def tie_boost(self, plugin_id: str, peer_ids: list[str]) -> float:
        return self.total_boost(plugin_id, peer_ids)

    def reset(self) -> None:
        self.pairs.clear()
        self.intents.clear()
        self.contexts.clear()

    async def flush(self) -> None:
        if self.path is not None:
            async with self._lock:
                await asyncio.to_thread(save_json, self.path, {
                    "version": 2, "pairs": dict(self.pairs), "intents": dict(self.intents), "contexts": dict(self.contexts),
                })


class TemplateCache:
    LIMIT = 256

    def __init__(self, path: Path | None = None, saved: dict | None = None) -> None:
        self.path = path
        self.entries: OrderedDict[str, dict] = OrderedDict()
        self._lock = asyncio.Lock()
        for key, entry in list(mapping(saved).items())[-self.LIMIT:]:
            entry = mapping(entry)
            prefix, suffix = entry.get("prefix"), entry.get("suffix")
            plugin_id, command = entry.get("plugin_id"), entry.get("command")
            if not (all(isinstance(value, str) for value in (prefix, suffix, plugin_id, command))
                    and self._specific(prefix, suffix) and plugin_id
                    and key == self._key(prefix, suffix)):
                continue
            self.entries[key] = {
                "prefix": prefix, "suffix": suffix, "plugin_id": plugin_id, "command": command,
                "hits": number(entry.get("hits"), 0, 0, 2**31 - 1), "ts": number(entry.get("ts"), 0.0, 0.0, time.time()),
            }
        self._frames = sorted(self.entries, key=self._specificity, reverse=True)
        self._revision = 0
        self._save_task: asyncio.Task | None = None

    @staticmethod
    def _key(prefix: str, suffix: str) -> str:
        return digest(prefix + "\0" + suffix)

    @staticmethod
    def _specific(prefix: str, suffix: str) -> bool:
        size = len(prefix.strip()) + len(suffix.strip())
        return 4 <= size <= 160 and any(char.isalnum() for char in prefix + suffix)

    def _specificity(self, key: str) -> int:
        entry = self.entries[key]
        return len(entry["prefix"]) + len(entry["suffix"])

    def learn(self, raw_query: str, decision: DecisionResult, config: RouterConfig,
              context: QueryContextSnapshot) -> None:
        if (not config.cache_ttl_sec or decision.cached or decision.none_won or not decision.candidates
                or context.cue or context.is_selection or context_cue(raw_query) or sensitive(raw_query, config)):
            return
        top = max(decision.candidates, key=lambda candidate: candidate.probability)
        param = top.extracted_query.strip()
        if (top.probability < 0.78 or not 2 <= len(param) <= 32 or COMPLEX_CLAUSE.search(param)
                or sensitive(param, config) or top.is_fallback):
            return
        canon = canonical_query(raw_query)
        slot = canonical_query(param)
        if not slot or canon.count(slot) != 1:
            return
        prefix, _, suffix = canon.partition(slot)
        if not self._specific(prefix, suffix) or any(sensitive(value, config) for value in (prefix, suffix)):
            return
        if not original_case_slot(canonical_text(raw_query), prefix, suffix):
            return
        command, _ = matched_command(raw_query, top.plugin)
        key = self._key(prefix, suffix)
        previous = self.entries.get(key, {})
        changed = key not in self.entries
        self.entries[key] = {"prefix": prefix, "suffix": suffix, "plugin_id": top.plugin.plugin_id,
                             "command": command, "hits": previous.get("hits", 0), "ts": time.time()}
        self.entries.move_to_end(key)
        if len(self.entries) > self.LIMIT:
            self.entries.popitem(last=False)
        if changed:
            self._frames = sorted(self.entries, key=self._specificity, reverse=True)
        self._revision += 1
        if self.path is not None and (self._save_task is None or self._save_task.done()):
            try:
                loop = asyncio.get_running_loop()
            except RuntimeError:
                return
            self._save_task = loop.create_task(self._flush_pending())

    async def _flush_pending(self) -> None:
        while True:
            revision = self._revision
            await self.flush()
            if revision == self._revision:
                return

    def lookup(self, raw_query: str, catalog: PluginCatalogSnapshot, config: RouterConfig,
               context: QueryContextSnapshot, hint_plugin: PluginDescriptor | None = None) -> DecisionResult | None:
        if (not self.entries or not config.cache_ttl_sec or context.cue or context.is_selection
                or context_cue(raw_query) or sensitive(raw_query, config)):
            return None
        start = time.perf_counter()
        original = canonical_text(raw_query)
        folded = original.casefold()
        for key in self._frames:
            frame = self.entries[key]
            prefix, suffix = frame["prefix"], frame["suffix"]
            plugin = catalog.by_id.get(frame["plugin_id"])
            if (plugin is None or (hint_plugin and plugin.plugin_id != hint_plugin.plugin_id)
                    or not folded.startswith(prefix) or not folded.endswith(suffix)):
                continue
            slot = original_case_slot(original, prefix, suffix)
            if (not slot or len(slot) > 32 or COMPLEX_CLAUSE.search(slot) or sensitive(slot, config)
                    or any(other.plugin_id != plugin.plugin_id and plugin_mentioned(slot, other) for other in catalog.plugins)
                    or mentioned_engines(slot, catalog)):
                continue
            command = frame["command"]
            if command and not any(c.command == command for c in plugin.commands):
                continue
            frame["hits"] += 1
            self.entries.move_to_end(key)
            result = LocalFastRouter._result(plugin, slot, start, probability=0.95,
                                             provider="template-cache", command=command)
            return replace(result, cached=True, template_key=key)
        return None

    def discard_matching(self, raw_query: str, template_key: str = "") -> None:
        folded = canonical_query(raw_query)
        if not template_key:
            for key in self._frames:
                frame = self.entries[key]
                prefix, suffix = frame["prefix"], frame["suffix"]
                if folded.startswith(prefix) and folded.endswith(suffix) and len(folded) > len(prefix) + len(suffix):
                    template_key = key
                    break
        if self.entries.pop(template_key, None) is not None:
            self._frames.remove(template_key)
            self._revision += 1

    async def flush(self) -> None:
        if self.path is not None:
            async with self._lock:
                if self.entries:
                    snapshot = {key: dict(value) for key, value in self.entries.items()}
                    await asyncio.to_thread(save_json, self.path, snapshot)
                else:
                    await asyncio.to_thread(remove_cache_file, self.path)

    async def close(self) -> None:
        if self._save_task is not None:
            await self._save_task
        await self.flush()

    async def clear(self) -> None:
        self.entries.clear()
        self._frames.clear()
        self._revision += 1
        await self.flush()


class RouterCache:
    SCALAR_FIELDS = (
        "extracted_param", "param_confidence", "choice_confidence", "provider_name", "model",
        "latency_ms", "degraded_note", "usage", "none_won", "none_prob", "needs_param_prob", "semantic_scores",
    )

    def __init__(self, path: Path | None = None, saved: dict | None = None, capacity: int = 256) -> None:
        self.capacity = capacity
        self.path = path
        self.entries: OrderedDict[CacheKey, tuple[float, float, dict]] = OrderedDict()
        self.hits = 0
        self.misses = 0
        self._private: set[CacheKey] = set()
        self._lock = asyncio.Lock()
        now = time.time()
        monotonic = time.monotonic()
        for key, item in list((saved or {}).items())[-capacity:]:
            expiry = number(mapping(item).get("expires"), 0.0, 0.0, now + 86400)
            result = mapping(mapping(item).get("result"))
            if re.fullmatch(r"[a-f0-9]{64}", key) and expiry > now and result:
                self.entries[key] = (monotonic + expiry - now, expiry, result)

    def _expire(self) -> None:
        now = time.monotonic()
        for key, (expiry, _, _) in list(self.entries.items()):
            if expiry <= now:
                self.discard(key)

    def __len__(self) -> int:
        self._expire()
        return len(self.entries)

    def get(self, key: CacheKey, catalog: PluginCatalogSnapshot, config: RouterConfig) -> DecisionResult | None:
        item = self.entries.get(key)
        if item and item[0] > time.monotonic():
            try:
                result = item[2]
                payload = json.dumps(result, ensure_ascii=False)
                if config.redact(payload) != payload:
                    raise ValueError()
                candidates = [
                    RouteCandidate(catalog.by_id[row["plugin_id"]], row["probability"], row["extracted_query"],
                                   row["target_query"], row["reason"], preferred_trigger=row["preferred_trigger"])
                    for row in result["candidates"]
                ]
                decision = DecisionResult(candidates, cached=True, **{name: result[name] for name in self.SCALAR_FIELDS if name != "semantic_scores" or name in result})
                if any(not 0 <= candidate.probability <= 1 for candidate in candidates):
                    raise ValueError()
            except (KeyError, ValueError, TypeError):
                self.discard(key)
            else:
                self.hits += 1
                self.entries.move_to_end(key)
                return decision
        elif item:
            self.discard(key)
        self.misses += 1
        return None

    def put(self, key: CacheKey, result: DecisionResult, config: RouterConfig, *, private: bool = False) -> None:
        ttl = config.cache_ttl_sec
        if ttl <= 0:
            return
        fields = {name: getattr(result, name) for name in self.SCALAR_FIELDS}
        fields["candidates"] = [
            dict(plugin_id=c.plugin.plugin_id, probability=c.probability, extracted_query=c.extracted_query,
                 target_query=c.target_query, reason=c.reason, preferred_trigger=c.preferred_trigger)
            for c in result.candidates
        ]
        payload = json.dumps(fields, ensure_ascii=False)
        if config.redact(payload) != payload:
            return
        self._expire()
        self.entries[key] = (time.monotonic() + ttl, time.time() + ttl, fields)
        self.entries.move_to_end(key)
        if private:
            self._private.add(key)
        while len(self.entries) > self.capacity:
            self.discard(next(iter(self.entries)))

    def discard(self, key: CacheKey) -> None:
        self.entries.pop(key, None)
        self._private.discard(key)

    def clear(self) -> None:
        self.entries.clear()
        self._private.clear()
        self.hits = self.misses = 0

    async def flush(self, *, remove: bool = False) -> None:
        if self.path is None:
            return
        async with self._lock:
            if remove:
                await asyncio.to_thread(remove_cache_file, self.path)
            else:
                self._expire()
                snapshot = {key: {"expires": expiry, "result": result}
                            for key, (_, expiry, result) in self.entries.items() if key not in self._private}
                await asyncio.to_thread(save_json, self.path, snapshot)


def skip_liquid_param(request: DecisionRequest) -> bool:
    context = request.query_context
    if (context.is_selection or context.cue == "page" and context.active_browser_url
            or context.cue == "clipboard" and context.clipboard_text):
        return True
    text = canonical_query(request.raw_query)
    cjk_count = len(CJK.findall(text))
    return (0 < cjk_count <= 4 and not re.search(r"[a-z0-9]", text, re.I)
            or bool(BROWSE_QUERY.fullmatch(text) and not COMPLEX_CLAUSE.search(text)))


def restore_slot_casing(raw_query: str, decision: DecisionResult) -> DecisionResult:
    if not decision.extracted_param:
        return decision
    text = canonical_text(raw_query)
    folded = text.casefold()
    slot = decision.extracted_param.casefold()
    if folded.count(slot) != 1:
        return decision
    prefix, _, suffix = folded.partition(slot)
    current = original_case_slot(text, prefix, suffix)
    if not current or current == decision.extracted_param:
        return decision
    candidates = [
        replace(candidate, extracted_query=current,
                target_query=candidate.plugin.build_target_query(current, candidate.preferred_trigger))
        if candidate.extracted_query.casefold() == slot else candidate
        for candidate in decision.candidates
    ]
    return replace(decision, extracted_param=current, candidates=candidates)


class DecisionRouterEngine:
    def __init__(self, registry: ProviderRegistry, reranker: CandidateReranker | None = None,
                 cache: RouterCache | None = None, templates: TemplateCache | None = None) -> None:
        self.registry = registry
        self.reranker = reranker or CalibratedProbabilityReranker()
        self.cache = cache if cache is not None else RouterCache()
        self.templates = templates if templates is not None else TemplateCache()
        self.stats = {"fast_hits": 0, "template_hits": 0, "liquid_skipped": 0}
        self.inflight: dict[CacheKey, asyncio.Task[DecisionResult]] = {}
        self._tasks: set[asyncio.Task[DecisionResult]] = set()
        self._cooldowns: dict[str, float] = {}
        self._cooldown_generation = 0

    def cache_key(self, raw_query: str, catalog: PluginCatalogSnapshot, config: RouterConfig,
                  context: QueryContextSnapshot | None = None) -> CacheKey:
        signature = context.prompt_sig() if context and (context.cue or context.is_selection) else ""
        return digest(json.dumps([
            "2.1", normalized(raw_query) if signature else canonical_query(raw_query),
            config.active_mode, config.effective_model, config.api_base_url,
            config.effective_subq_model, config.subq_base_url, config.effective_liquid_param_model, catalog.fingerprint,
            config.semantic_rerank, config.share_context, signature,
        ], ensure_ascii=False))

    def discard(self, key: CacheKey) -> None:
        self.cache.discard(key)
        self.inflight.pop(key, None)

    async def clear(self, *, reset_cooldown: bool = False) -> None:
        self.cache.clear()
        self.inflight.clear()
        if reset_cooldown:
            self._cooldown_generation += 1
            self._cooldowns.clear()
        await asyncio.gather(self.cache.flush(remove=True), self.templates.clear())

    async def close(self) -> None:
        tasks = tuple(self._tasks)
        for task in tasks:
            task.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)
        await asyncio.gather(self.cache.flush(), self.templates.close())

    def cooldown_remaining(self, provider: str = "") -> float:
        until = self._cooldowns.get(provider, 0.0) if provider else max(self._cooldowns.values(), default=0.0)
        return max(0.0, until - time.monotonic())

    async def route(self, raw_query: str, catalog: PluginCatalogSnapshot, config: RouterConfig,
                    context: QueryContextSnapshot | None = None, *, global_query: bool = False,
                    hint_plugin: PluginDescriptor | None = None) -> DecisionResult:
        context = context or QueryContextSnapshot()
        key = self.cache_key(raw_query, catalog, config, context)
        decision = self.cache.get(key, catalog, config) if config.cache_ttl_sec else None
        if decision is not None and not (context.cue or context.is_selection):
            decision = restore_slot_casing(raw_query, decision)
        if decision is None:
            decision = self.templates.lookup(raw_query, catalog, config, context, hint_plugin)
            if decision is not None:
                self.stats["template_hits"] += 1
        if decision is None:
            if not config.active_mode:
                raise MissingApiKeyError()
            task = self.inflight.get(key)
            if task is None:
                request = DecisionRequest(
                    raw_query, normalized(raw_query), catalog, config.effective_model, config.api_base_url,
                    config.api_key, config.max_recommendations, subq_api_key=config.subq_api_key,
                    subq_model=config.effective_subq_model, subq_base_url=config.subq_base_url,
                    liquid_param_model=config.effective_liquid_param_model, routing_mode=config.active_mode,
                    query_context=context, share_context=config.share_context, global_query=global_query, hint_plugin=hint_plugin,
                )
                task = asyncio.create_task(self._decide(key, request, config, self._cooldown_generation))
                self.inflight[key] = task
                self._tasks.add(task)

                def complete(done: asyncio.Task) -> None:
                    self._tasks.discard(done)
                    if self.inflight.get(key) is done:
                        del self.inflight[key]
                    if not done.cancelled():
                        done.exception()

                task.add_done_callback(complete)
            decision = await asyncio.shield(task)
        return replace(decision, candidates=self.reranker.rerank(
            raw_query, decision.candidates, catalog, config=config, context=context, scores=decision.semantic_scores,
        ))

    async def _decide(self, key: CacheKey, request: DecisionRequest, config: RouterConfig,
                      generation: int) -> DecisionResult:
        timeout = min(config.timeout_ms, 2200) / 1000 if request.global_query else config.timeout_ms / 1000
        start = time.monotonic()
        deadline = start + timeout

        async def call(provider: str, *, param_only: bool = False):
            remaining = self.cooldown_remaining(provider)
            if remaining:
                raise RateLimitError(remaining)
            engine = self.registry.get(provider)
            remaining_budget = deadline - time.monotonic()
            if remaining_budget <= 0:
                raise TimeoutError_()
            try:
                if param_only:
                    return await engine.decide_param_only(request, timeout_sec=remaining_budget)
                return await engine.decide(request, timeout_sec=remaining_budget)
            except RateLimitError as error:
                if generation == self._cooldown_generation:
                    self._cooldowns[provider] = time.monotonic() + min(error.retry_after_sec or 10.0, 60.0)
                raise

        mode = request.routing_mode
        if request.hint_plugin is not None:
            plugin = request.hint_plugin
            param, found, usage, note = "", 0.0, {}, ""
            if request.api_key and mode != "subq":
                try:
                    param, found, _, usage = await call("liquid", param_only=True)
                except DecisionRouterError:
                    param = local_parameter(request.raw_query, plugin)
                    note = "liquid-param-fallback"
            else:
                param = local_parameter(request.raw_query, plugin)
                note = "liquid-param-fallback"
            candidates = apply_parameter([RouteCandidate(plugin, 0.98, "", "", "plugin-hint")], param)
            decision = DecisionResult(candidates, candidates[0].extracted_query, found, 0.98, "plugin-hint",
                                      request.liquid_param_model, 0.0, usage=usage, degraded_note=note)
        elif mode in {"liquid", "subq"}:
            decision = await call(mode)
        else:
            skip = mode == "dual_fast" and skip_liquid_param(request)
            if skip:
                self.stats["liquid_skipped"] += 1
                try:
                    subq, liquid = await call("subq"), None
                except DecisionRouterError as error:
                    subq, liquid = error, None
            else:
                subq, liquid = await asyncio.gather(
                    call("subq"), call("liquid", param_only=mode == "dual_fast"), return_exceptions=True
                )
            for outcome in (subq, liquid):
                if isinstance(outcome, BaseException) and not isinstance(outcome, DecisionRouterError):
                    raise outcome
            if isinstance(subq, DecisionRouterError):
                if mode == "dual_fast":
                    now = time.monotonic()
                    if deadline - now < 0.8:
                        deadline = max(deadline, now + min(timeout, 2.0))
                    liquid = await call("liquid")
                if isinstance(liquid, DecisionRouterError):
                    raise liquid
                decision = replace(liquid, degraded_note="subq-fallback-to-liquid")
            elif isinstance(liquid, DecisionRouterError):
                note = "liquid-param-fallback" if mode == "dual_fast" else "liquid-fallback-to-subq"
                decision = replace(subq, degraded_note=note)
            elif skip:
                decision = replace(subq, provider_name=mode)
            elif mode == "dual_fast":
                param, found, _, usage = liquid
                if (subq.needs_param_prob or 0.0) < 0.35 and not (found >= 0.75 and param):
                    param = ""
                candidates = apply_parameter(subq.candidates, param)
                if BROWSE_QUERY.fullmatch(canonical_query(request.raw_query)):
                    candidates = [
                        replace(c, extracted_query="", target_query=c.plugin.build_target_query(""))
                        if matched_command(request.raw_query, c.plugin)[0] in BROWSE_COMMANDS else c for c in candidates
                    ]
                decision = replace(subq, candidates=candidates,
                                   extracted_param=candidates[0].extracted_query if candidates else param,
                                   param_confidence=found if param else 0.0,
                                   provider_name=mode, model=f"{request.subq_model} + {request.liquid_param_model}",
                                   usage={"subq": subq.usage, "liquid": usage})
            else:
                decision = self._fuse(request, subq, liquid)

        remaining = deadline - time.monotonic()
        top = sorted(decision.candidates, key=lambda c: -c.probability)[:4]
        if (config.semantic_rerank and request.subq_api_key and not request.query_context.is_selection
                and not decision.none_won and remaining >= 0.7 and len(top) >= 2 and top[0].probability < 0.65
                and top[0].probability - top[1].probability <= 0.12 and not self.cooldown_remaining("subq")):
            descriptions = [candidate.plugin.build_criteria_text() for candidate in top]
            scores = await self.registry.get("subq").score_items(request, descriptions, timeout_sec=remaining)
            decision = replace(decision, semantic_scores={top[index].plugin.plugin_id: score for index, score in scores.items()})
        decision = replace(decision, latency_ms=(time.monotonic() - start) * 1000, model=request.redact(decision.model))
        if self.inflight.get(key) is asyncio.current_task() and decision.degraded_note in {"", "choice-only fallback"}:
            context = request.query_context
            if not sensitive(decision.extracted_param, config) and not any(
                sensitive(candidate.extracted_query, config) or sensitive(candidate.target_query, config)
                for candidate in decision.candidates
            ):
                self.cache.put(key, decision, config, private=bool(context.cue or context.is_selection or context_cue(request.raw_query)))
                if request.hint_plugin is None:
                    self.templates.learn(request.raw_query, decision, config, context)
        return decision

    @staticmethod
    def _fuse(request: DecisionRequest, subq: DecisionResult, liquid: DecisionResult) -> DecisionResult:
        left = {candidate.plugin.plugin_id: candidate.probability for candidate in subq.candidates}
        right = {candidate.plugin.plugin_id: candidate.probability for candidate in liquid.candidates}
        candidates = [
            RouteCandidate(plugin, 0.58 * left.get(pid, 0.0) + 0.42 * right.get(pid, 0.0), "", "", "dual_ensemble")
            for pid, plugin in request.catalog.by_id.items()
        ]
        candidates.sort(key=lambda candidate: -candidate.probability)
        best = candidates[0].probability if candidates else 0.0
        none = 0.58 * subq.none_prob + 0.42 * liquid.none_prob
        param = liquid.extracted_param if (subq.needs_param_prob or 0.0) >= 0.35 else ""
        return replace(liquid, candidates=apply_parameter(candidates, param), extracted_param=param,
                       param_confidence=liquid.param_confidence if param else 0.0,
                       choice_confidence=max(best, none), provider_name="dual_ensemble",
                       model=f"{request.subq_model} + {request.model}", none_prob=none, none_won=none > best,
                       needs_param_prob=subq.needs_param_prob, usage={"subq": subq.usage, "liquid": liquid.usage})


COMMANDS = {
    "plugins": "plugins", "list": "plugins", "插件": "plugins",
    "refresh": "refresh", "reload": "refresh", "刷新": "refresh",
    "status": "status", "状态": "status",
    "clear": "clear", "清除缓存": "clear",
    "prefs": "prefs", "preferences": "prefs", "偏好": "prefs",
}
SETTING_KEYS = (
    "api_key", "model", "custom_model", "api_base_url", "custom_trigger_keywords",
    "confidence_threshold", "debounce_ms", "timeout_ms", "cache_ttl_sec", "max_recommendations",
    "include_system_plugins", "excluded_plugins", "show_preview",
    "routing_mode", "subq_api_key", "subq_model", "subq_custom_model", "subq_base_url", "liquid_param_model",
    "global_routing", "share_context", "context_awareness", "semantic_rerank",
)


UI_TEXT = {
    "en_US": {
        "router_group": "Decision Router",
        "prefs_title": "Routing preferences",
        "prefs_summary": "{pairs} pairs · {intents} intent signals · {contexts} app signals",
        "clear_prefs": "Clear learned preferences",
        "ctx_page": "Page", "ctx_clipboard": "Clipboard", "ctx_selection": "Selection",
        "sensitive_query": "Remove credentials or tokens before routing this query.",
        "open_item": "Open item",
        "routing_mode": "Routing mode",
        "active_mode": "Active mode",
        "extraction_model": "Liquid extraction model",
        "persistent": "persistent cache",
        "memory_only": "memory cache",
        "preferences": "Learned preference pairs {count}",
        "savings": "Local routes {fast_hits} · Template hits {template_hits} · Liquid extractions skipped {liquid_skipped}",
        "subq-fallback-to-liquid": "SubQ unavailable. Routed with Liquid.",
        "liquid-param-fallback": "Liquid extraction unavailable. Used local parameter extraction.",
        "liquid-fallback-to-subq": "Liquid unavailable. Routed with SubQ.",
        "clear": "Decision cache cleared",
        "refresh": "Plugin catalog refreshed · {count} available",
        "catalog_empty": "No routable plugins found",
        "status": "Decision Router status",
        "configured": "Configured",
        "not_set": "Not Set",
        "invalid": "(invalid)",
        "provider": "Provider",
        "model": "Model",
        "host": "Endpoint host",
        "api_key": "API Key",
        "cache": "Cache {count} entries · {hits} hits · {misses} misses",
        "catalog": "Catalog {count} routable plugins",
        "cooldown": "Rate limit cooldown {seconds:.1f}s",
        "cooldown_inactive": "Rate limit cooldown inactive",
        "retry_in": "Try again in {seconds:.1f}s.",
        "usage": "Describe what you want to find or open",
        "usage_example": "Try dr find yesterday’s downloaded PDF",
        "list_plugins": "List plugins",
        "show_status": "Show status",
        "low_title": "No high-confidence plugin match (threshold {threshold:.0%})",
        "low_detail": "Try a more specific query.",
        "none_detail": "Liquid selected no matching plugin",
        "split_note": "Multiple plugins matched similar intents.",
        "local_prefix": "Local match · ",
        "low_conf_prefix": "Low confidence · ",
        "param_label": "Extracted parameter",
        "target_label": "Target query",
        "confidence": "Confidence",
        "cached": "Cached",
        "open": "(open)",
        "empty": "(empty)",
        "local_matching": "local matching",
        "probabilities": "Candidate probabilities",
        "local_scores": "Local match scores",
        "choice_only": "Choice-only fallback",
        "local_note": "Local keyword match",
        "jump": "Jump to {name}",
        "open_without": "Open {name} without parameter",
        "copy": "Copy target query",
        "reroute": "Re-route (bypass cache)",
    },
    "zh_CN": {
        "router_group": "智能路由",
        "prefs_title": "路由偏好",
        "prefs_summary": "{pairs} 组插件比较 · {intents} 个意图信号 · {contexts} 个应用信号",
        "clear_prefs": "清除已学习的偏好",
        "ctx_page": "当前网页", "ctx_clipboard": "剪贴板", "ctx_selection": "选中",
        "sensitive_query": "请移除查询中的凭据或令牌后重试。",
        "open_item": "打开此项",
        "routing_mode": "路由模式",
        "active_mode": "实际模式",
        "extraction_model": "Liquid 参数提取模型",
        "persistent": "持久缓存",
        "memory_only": "内存缓存",
        "preferences": "已学习 {count} 组插件偏好",
        "savings": "本地路由 {fast_hits} 次 · 模板命中 {template_hits} 次 · 跳过 Liquid 提取 {liquid_skipped} 次",
        "subq-fallback-to-liquid": "SubQ 暂不可用，已使用 Liquid 路由。",
        "liquid-param-fallback": "Liquid 参数提取暂不可用，已使用本地提取。",
        "liquid-fallback-to-subq": "Liquid 暂不可用，已使用 SubQ 路由。",
        "clear": "已清除决策缓存",
        "refresh": "插件目录已刷新 · {count} 个可用",
        "catalog_empty": "没有可跳转的插件",
        "status": "智能路由状态",
        "configured": "已配置",
        "not_set": "未配置",
        "invalid": "（无效）",
        "provider": "服务",
        "model": "模型",
        "host": "端点主机",
        "api_key": "API 密钥",
        "cache": "缓存 {count} 条 · 命中 {hits} 次 · 未命中 {misses} 次",
        "catalog": "目录中有 {count} 个可跳转的插件",
        "cooldown": "限流冷却剩余 {seconds:.1f} 秒",
        "cooldown_inactive": "未处于限流冷却",
        "retry_in": "请在 {seconds:.1f} 秒后重试。",
        "usage": "输入你想查找或打开的内容",
        "usage_example": "例如 dr 找一下昨天下载的 PDF",
        "list_plugins": "列出插件",
        "show_status": "查看状态",
        "low_title": "插件匹配未达到置信度阈值（{threshold:.0%}）",
        "low_detail": "可以试试更具体的描述。",
        "none_detail": "Liquid 未选中匹配的插件",
        "split_note": "多个插件匹配了相近的意图。",
        "local_prefix": "本地匹配 · ",
        "low_conf_prefix": "低置信度 · ",
        "param_label": "提取参数",
        "target_label": "跳转指令",
        "confidence": "置信度",
        "cached": "来自缓存",
        "open": "（打开）",
        "empty": "（空）",
        "local_matching": "本地匹配",
        "probabilities": "候选插件概率",
        "local_scores": "本地匹配分数",
        "choice_only": "服务暂仅支持插件选择",
        "local_note": "使用本地关键词匹配",
        "jump": "跳转到 {name}",
        "open_without": "直接打开 {name}",
        "copy": "复制跳转指令",
        "reroute": "重新识别（跳过缓存）",
    },
}

UI_ERRORS_ZH = {
    MissingApiKeyError: ("尚未配置决策引擎 API 密钥", "请在 Wox 设置中配置所选引擎的密钥，或设置 LIQUID_API_KEY 或 SUBQ_API_KEY。"),
    AuthError: ("决策引擎鉴权失败（401/403）", "请检查 API 密钥及所选模型的访问权限。"),
    RateLimitError: ("决策引擎请求触发限流（429）", "请稍后重试。"),
    TimeoutError_: ("决策引擎请求超时", "请重试，或在 Wox 设置中延长请求超时时间。"),
    NetworkError: ("无法连接决策引擎", "请检查端点、网络连接和代理设置。"),
    SchemaError: ("决策引擎响应格式异常", "请确认配置的端点和模型支持 System One。"),
    DecisionRouterError: ("路由失败", "请重试。"),
}


def markdown_text(value: str) -> str:
    value = " ".join(value.split()).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return re.sub(r"([\\_*{}\[\]()#+\-!|])", r"\\\1", value)


class DecisionRouterPlugin(Plugin):
    def __init__(self) -> None:
        self.api: PublicAPI
        self.config = RouterConfig()
        self._settings: dict[str, str] = {}
        self._settings_lock = asyncio.Lock()
        self._registered: dict[str, int] = {}
        self._session_seq: OrderedDict[str, tuple[int, str]] = OrderedDict()
        self._sequence = 0
        self._warm_task: asyncio.Task | None = None
        self._prewarm_task: asyncio.Task | None = None
        self.context_collector = ContextCollector()
        self._unloaded = False
        self._locale = "en_US"
        self.icon = WoxImage.new_emoji("🧭")

    async def init(self, ctx: Context, params: PluginInitParams) -> None:
        self.api = params.api
        if hasattr(self.api, "get_translation"):
            try:
                code = await self.api.get_translation(ctx, "lang_code")
            except Exception:
                code = "en_US"
            self._locale = "zh_CN" if code == "zh_CN" else "en_US"
        self.executor: ExecutionStrategy = QueryJumpExecutor(self.api)
        self.tools = PluginToolOrchestrator(self.api)
        self.catalog = PluginCatalogService(self.api, self.tools)
        registry = ProviderRegistry(self.catalog.db_path)
        self.http = registry.client
        cache_folder = None
        if hasattr(self.api, "get_cache_folder"):
            try:
                folder = await self.api.get_cache_folder(ctx)
                if folder:
                    candidate_folder = Path(folder).resolve()
                    if not candidate_folder.is_relative_to(Path(__file__).resolve().parent):
                        cache_folder = candidate_folder
            except Exception:
                pass
        cache_path = cache_folder / "decision_cache.json" if cache_folder else None
        preferences_path = cache_folder / "preferences.json" if cache_folder else None
        templates_path = cache_folder / "templates.json" if cache_folder else None
        cache_data, preferences_data, template_data = await asyncio.gather(
            asyncio.to_thread(load_json, cache_path), asyncio.to_thread(load_json, preferences_path),
            asyncio.to_thread(load_json, templates_path),
        )
        self.preferences = PreferenceStore(preferences_path, preferences_data)
        self.engine = DecisionRouterEngine(registry, CalibratedProbabilityReranker(self.preferences),
                                           RouterCache(cache_path, cache_data), TemplateCache(templates_path, template_data))
        self.icon = metadata_icon(read_metadata(Path(__file__), inline=True).get("Icon"),
                                  Path(__file__).parent) or self.icon
        await self._reload_config(ctx)
        custom = self._settings.get("custom_model", "")
        if (self._settings.get("model") == "custom" and custom in {"d1.2", "d1.2-ultra", "d1.3-ultra"}
                and hasattr(self.api, "set_setting")):
            try:
                result = await self.api.set_setting(ctx, SetSettingOption(key="model", value=custom))
                if getattr(result, "success", True):
                    self._settings["model"] = custom
                    self.config = RouterConfig.from_settings(self._settings)
            except Exception:
                pass
        await self.api.on_setting_changed(ctx, self._on_setting_changed)
        await self.api.on_unload(ctx, self.unload)
        if hasattr(self.api, "on_enter_plugin_query"):
            await self.api.on_enter_plugin_query(ctx, self._on_enter_query)
        await self._sync_triggers(ctx)
        self._warm_task = asyncio.create_task(self._warm_catalog(ctx))
        self._schedule_prewarm()

    async def _on_enter_query(self, ctx: Context) -> None:
        self._schedule_prewarm()

    def _schedule_prewarm(self) -> None:
        if self._unloaded or (self._prewarm_task is not None and not self._prewarm_task.done()):
            return
        if self.config.api_key or self.config.subq_api_key:
            self._prewarm_task = asyncio.create_task(self._prewarm_connections())

    async def _prewarm_connections(self) -> None:
        config = self.config
        urls = [url for key, url in ((config.api_key, config.api_base_url),
                                    (config.subq_api_key, config.subq_base_url)) if key]
        if urls:
            await asyncio.to_thread(self.http.prewarm, urls)

    async def _reload_config(self, ctx: Context) -> None:
        values = await asyncio.gather(
            *(self.api.get_setting(ctx, key) for key in SETTING_KEYS), return_exceptions=True
        )
        self._settings = {key: string(value) for key, value in zip(SETTING_KEYS, values, strict=True)}
        self.config = RouterConfig.from_settings(self._settings)

    async def _warm_catalog(self, ctx: Context) -> None:
        try:
            await self.catalog.get(ctx, self.config)
        except Exception:
            # Normal launcher queries can retry discovery if startup discovery fails.
            return

    async def _on_setting_changed(self, ctx: Context, key: str, value: str) -> None:
        if key not in SETTING_KEYS or self._unloaded:
            return
        async with self._settings_lock:
            before = self.config
            self._settings[key] = value
            self.config = RouterConfig.from_settings(self._settings)
            provider_settings = {
                "api_key", "model", "custom_model", "api_base_url", "routing_mode", "subq_api_key",
                "subq_model", "subq_custom_model", "subq_base_url", "liquid_param_model",
            }
            if key in provider_settings | {"timeout_ms", "cache_ttl_sec", "share_context"}:
                await self.engine.clear(reset_cooldown=key in provider_settings)
            if (before.custom_trigger_keywords != self.config.custom_trigger_keywords
                    or before.debounce_ms != self.config.debounce_ms):
                await self._sync_triggers(ctx)
            if key in {"include_system_plugins", "excluded_plugins", "custom_trigger_keywords"}:
                self.catalog.invalidate()

    async def _sync_triggers(self, ctx: Context) -> None:
        desired = {} if self._unloaded else {
            keyword: self.config.debounce_ms for keyword in self.config.custom_trigger_keywords
        }
        for keyword in sorted(self._registered.keys() - desired.keys()):
            try:
                result = await self.api.unregister_trigger_keyword(ctx, UnregisterTriggerKeywordOption(keyword=keyword))
                if result.success:
                    self._registered.pop(keyword, None)
            except Exception:
                continue
        for keyword, debounce in desired.items():
            if self._registered.get(keyword) == debounce:
                continue
            try:
                result = await self.api.register_trigger_keyword(
                    ctx, RegisterTriggerKeywordOption(keyword=keyword, debounce_ms=debounce)
                )
                if result.success:
                    self._registered[keyword] = debounce
            except Exception:
                continue

    async def unload(self, ctx: Context) -> None:
        if self._unloaded:
            return
        self._unloaded = True
        self._session_seq.clear()
        if self._warm_task:
            self._warm_task.cancel()
            await asyncio.gather(self._warm_task, return_exceptions=True)
        if self._prewarm_task is not None:
            self._prewarm_task.cancel()
            await asyncio.gather(self._prewarm_task, return_exceptions=True)
        self.http.close_all()
        await asyncio.gather(self.catalog.close(), self.engine.close(), self.preferences.flush())
        async with self._settings_lock:
            await self._sync_triggers(ctx)

    def _result_icon(self, descriptor: PluginDescriptor, config: RouterConfig) -> WoxImage:
        icon = descriptor.icon
        if icon and config.redact(icon.image_data) == icon.image_data:
            return icon
        return self.icon

    @staticmethod
    def _action(ctx: Context, name: str, handler: Callable[[Context], Awaitable[None]], *,
                default: bool = False, keep_open: bool = True, hotkey: str = "") -> ResultAction:
        async def execute(action_ctx: Context | ActionContext, _action: ActionContext | None = None) -> None:
            await handler(action_ctx if isinstance(action_ctx, Context) else ctx)

        return ResultAction(name=name, action=execute, type=ResultActionType.EXECUTE,
                            is_default=default, prevent_hide_after_action=keep_open, hotkey=hotkey)

    def _jump(self, ctx: Context, name: str, query_text: str, *, default: bool = True) -> ResultAction:
        async def jump(action_ctx: Context) -> None:
            await self.executor.execute(action_ctx, query_text)

        return self._action(ctx, name, jump, default=default)

    def _notice(self, ctx: Context, kind: str, title: str, subtitle: str = "",
                score: int = 1100, actions: list[ResultAction] | None = None) -> Result:
        return Result(
            id=digest(f"{PLUGIN_ID}:{kind}"),
            title=self.config.redact(title), sub_title=self.config.redact(subtitle), icon=self.icon,
            score=score, actions=actions or [],
        )

    def _error_text(self, error: DecisionRouterError) -> tuple[str, str]:
        if self._locale == "en_US":
            return error.user_title, error.user_subtitle
        if isinstance(error, ProviderError):
            title = "决策引擎请求失败"
            if error.status:
                title += f"（HTTP {error.status}）"
            subtitle = "服务返回了服务器错误，请稍后重试。" if error.retryable else "请在 Wox 设置中检查端点和模型。"
            return title, subtitle
        return UI_ERRORS_ZH.get(type(error), UI_ERRORS_ZH[DecisionRouterError])

    async def _utility(self, ctx: Context, command: str, config: RouterConfig) -> QueryResponse:
        t = UI_TEXT[self._locale]
        if command == "prefs":
            async def clear_prefs(action_ctx: Context) -> None:
                self.preferences.reset()
                await self.preferences.flush()
                await self.api.refresh_query(action_ctx, RefreshQueryParam())

            summary = t["prefs_summary"].format(pairs=len(self.preferences.pairs), intents=len(self.preferences.intents),
                                                contexts=len(self.preferences.contexts))
            action = self._action(ctx, t["clear_prefs"], clear_prefs, default=True)
            return QueryResponse(results=[self._notice(ctx, "prefs", t["prefs_title"], summary, actions=[action])])
        if command == "clear":
            await self.engine.clear()
            return QueryResponse(results=[self._notice(ctx, "clear", t["clear"])])
        if command == "refresh":
            self.catalog.invalidate()
            await self.engine.clear(reset_cooldown=True)
        catalog = await self.catalog.get(ctx, config)
        if command == "refresh":
            return QueryResponse(results=[self._notice(
                ctx, "refresh", t["refresh"].format(count=len(catalog.plugins))
            )])
        if command == "status":
            def masked(key: str) -> str:
                if not key:
                    return t["not_set"]
                return t["configured"] + (f" (****{key[-4:]})" if len(key) > 4 else "")

            mode = config.active_mode or t["not_set"]
            liquid_host = endpoint_host(config.api_base_url) or t["invalid"]
            subq_host = endpoint_host(config.subq_base_url) or t["invalid"]
            cooldown = self.engine.cooldown_remaining()
            status = self._notice(ctx, "status", t["status"], f"{config.routing_mode} · {t['active_mode']} {mode}")
            lines = [
                f"{t['routing_mode']} {config.routing_mode} · {t['active_mode']} {mode}",
                f"SubQ · {config.effective_subq_model} · {subq_host} · {t['api_key']} {masked(config.subq_api_key)}",
                f"Liquid · {config.effective_model} · {liquid_host} · {t['api_key']} {masked(config.api_key)}",
                f"{t['extraction_model']} {config.effective_liquid_param_model}",
                t["cache"].format(count=len(self.engine.cache), hits=self.engine.cache.hits, misses=self.engine.cache.misses)
                + f" · {t['persistent'] if self.engine.cache.path else t['memory_only']}",
                t["catalog"].format(count=len(catalog.plugins)),
                t["preferences"].format(count=len(self.preferences.wins)),
                t["savings"].format(**self.engine.stats),
                t["cooldown"].format(seconds=cooldown) if cooldown else t["cooldown_inactive"],
            ]
            status.preview = WoxPreview(
                preview_type=WoxPreviewType.MARKDOWN,
                preview_data="\n".join("- " + markdown_text(config.redact(line)) for line in lines),
            )
            return QueryResponse(results=[status])

        results = []
        for index, descriptor in enumerate(catalog.plugins):
            name = config.redact(descriptor.name)
            target = descriptor.build_target_query("")
            results.append(Result(
                id=digest(f"plugins:{descriptor.plugin_id}"),
                title=name, sub_title=config.redact(
                    f"{', '.join(descriptor.trigger_keywords)} · {descriptor.description}".rstrip(" ·")
                ),
                icon=self._result_icon(descriptor, config), score=len(catalog.plugins) - index,
                actions=[self._jump(ctx, t["jump"].format(name=name), config.redact(target))],
            ))
        return QueryResponse(results=results or [self._notice(ctx, "catalog-empty", t["catalog_empty"])])

    async def query(self, ctx: Context, query: Query) -> QueryResponse:
        if self._unloaded:
            return QueryResponse(results=[])
        config = self.config
        t = UI_TEXT[self._locale]
        text = query.search.strip()
        global_query = query.type == QueryType.INPUT and not query.trigger_keyword
        selection_query = query.type == QueryType.SELECTION
        if global_query:
            text = text or string(getattr(query, "raw_query", ""))
            if not SmartIntentGate.should_route(text, self.catalog.snapshot, config):
                return QueryResponse(results=[])
        command = None if global_query or selection_query else COMMANDS.get(query.command.strip().casefold())
        if not global_query and not selection_query and not command and not query.command and text:
            command = COMMANDS.get(text.split(maxsplit=1)[0].casefold())
        session = query.session_id or query.trigger_keyword or "dr"
        self._sequence += 1
        sequence_id = self._sequence
        signature = command or text
        # Compare the sequence while debouncing, and allow duplicate requests to
        # share results once they are routing. Never retain pasted keys here.
        signature = digest(signature)
        self._session_seq[session] = (sequence_id, signature)
        self._session_seq.move_to_end(session)
        while len(self._session_seq) > 256:
            self._session_seq.popitem(last=False)

        if command:
            try:
                return await self._utility(ctx, command, config)
            except DecisionRouterError as error:
                return QueryResponse(results=[self._notice(ctx, "utility-error", *self._error_text(error))])
        if len(text) <= 1 and not selection_query:
            return QueryResponse(results=[self._notice(
                ctx, "usage", t["usage"], t["usage_example"],
                actions=[self._jump(ctx, t["list_plugins"], "dr plugins"),
                         self._jump(ctx, t["show_status"], "dr status", default=False)],
            )])

        start = time.perf_counter()
        parts = text.split(maxsplit=1)
        snapshot = self.catalog.snapshot
        if not global_query and not selection_query and snapshot and time.monotonic() - snapshot.built_at < CATALOG_TTL:
            fast = LocalFastRouter.exact_trigger(parts, snapshot, config, start)
            if fast is not None:
                return QueryResponse(results=self._render(ctx, query, text, snapshot, config, fast))

        custom = query.trigger_keyword.casefold() in self._registered
        extra_debounce = (0 if custom or global_query or selection_query else
                          max(0, config.debounce_ms - EXPLICIT_DEBOUNCE_MS))
        if extra_debounce:
            await asyncio.sleep(extra_debounce / 1000)
            if self._session_seq.get(session) != (sequence_id, signature):
                return QueryResponse(results=[])

        def superseded() -> bool:
            current = self._session_seq.get(session)
            return self._unloaded or self.config is not config or current is None or current[1] != signature

        catalog = self.catalog.snapshot if selection_query and not text else await self.catalog.get(ctx, config)
        if superseded() or catalog is None:
            return QueryResponse(results=[])
        if global_query and not SmartIntentGate.should_route(text, catalog, config):
            return QueryResponse(results=[])
        if not global_query and not selection_query:
            fast = LocalFastRouter.exact_trigger(parts, catalog, config, start)
            if fast is not None:
                return QueryResponse(results=self._render(ctx, query, text, catalog, config, fast))
        if not catalog.plugins and config.active_mode:
            if global_query or selection_query:
                return QueryResponse(results=[])
            return QueryResponse(results=[self._notice(ctx, "catalog-empty", t["catalog_empty"])])
        route_text = "" if sensitive(text, config) else text
        if text and not route_text:
            if global_query:
                return QueryResponse(results=[])
            return QueryResponse(results=[self._notice(ctx, "redacted", t["sensitive_query"])])
        context = await self.context_collector.collect(query, config, route_text)
        if superseded():
            return QueryResponse(results=[])
        if selection_query and not text:
            return QueryResponse(results=self._selection_results(ctx, query, catalog, config, context))
        fast, hint_plugin = LocalFastRouter.route(route_text, catalog, config, context, start)
        if fast is not None:
            return QueryResponse(results=self._render(ctx, query, text, catalog, config, fast,
                                                      context=context, global_query=global_query))
        error_notice = []
        start = time.monotonic()
        try:
            decision = await self.engine.route(route_text, catalog, config, context, global_query=global_query,
                                               hint_plugin=hint_plugin)
        except DecisionRouterError as error:
            if superseded() or global_query:
                return QueryResponse(results=[])
            title, subtitle = self._error_text(error)
            if isinstance(error, RateLimitError):
                subtitle = t["retry_in"].format(seconds=self.engine.cooldown_remaining())
            error_notice.append(self._notice(ctx, type(error).__name__, title, subtitle, score=1))
            if not error.retryable and not isinstance(error, MissingApiKeyError):
                return QueryResponse(results=error_notice)
            local = local_fallback_candidates(config.redact(text), catalog, config.max_recommendations)
            decision = DecisionResult(local, "", 0.0, 0.0, "local", "", (time.monotonic() - start) * 1000,
                                      degraded_note="Local keyword match")
        if superseded():
            return QueryResponse(results=[])
        results = self._render(ctx, query, text, catalog, config, decision, context=context, global_query=global_query)
        if (not error_notice and results and not decision.none_won and decision.candidates
                and decision.provider_name not in {"template-cache", "plugin-hint"}
                and decision.candidates[0].probability >= config.confidence_threshold
                and config.semantic_rerank and query.trigger_keyword.casefold() in BUILTIN_TRIGGERS
                and (config.share_context or not context.cue)
                and not global_query and not selection_query):
            items = await self._tool_results(ctx, query, decision.candidates[0], route_text, catalog, config)
            if superseded():
                return QueryResponse(results=[])
            if items:
                next_score = results[1].score if len(results) > 1 else 1
                for index, item in enumerate(items, start=1):
                    item.score = max(next_score, results[0].score - index)
                results[1:1] = items
        return QueryResponse(results=results + error_notice)

    def _selection_results(self, ctx: Context, query: Query, catalog: PluginCatalogSnapshot, config: RouterConfig,
                           context: QueryContextSnapshot) -> list[Result]:
        if context.selection_redacted or not (context.selection_text or context.selection_files):
            return []
        param = context.selection_text or " ".join(context.selection_files)
        if context.selection_files:
            terms = ("file search", "file", "folder", "文件", "文件夹")
        elif is_url(param):
            terms = ("bookmark", "书签", "收藏", "url")
        else:
            terms = ("web search", "ai chat", "notes", "snippet", "笔记", "搜索")
        relevant = [
            (next((i for i, term in enumerate(terms) if term in f"{plugin.name} {plugin.description}".casefold()), len(terms)), plugin)
            for plugin in catalog.plugins
        ]
        relevant.sort(key=lambda pair: pair[0])
        candidates = [
            RouteCandidate(plugin, 0.0, param, plugin.build_target_query(param), "selection", context_badge="selection")
            for rank, plugin in relevant if rank < len(terms)
        ][:config.max_recommendations]
        decision = DecisionResult(candidates, param, 1.0, 0.0, "selection", "", 0.0)
        return self._render(ctx, query, "", catalog, config, decision, context=context)

    async def _tool_results(self, ctx: Context, query: Query, candidate: RouteCandidate, text: str,
                            catalog: PluginCatalogSnapshot, config: RouterConfig) -> list[Result]:
        plugin = candidate.plugin
        found = []
        for tool in plugin.tools:
            annotation = tool_annotations(tool.get("annotations"))
            name = string(tool.get("name"))
            if (not name or annotation.get("read_only") is not True
                    or annotation.get("destructive") or annotation.get("requires_ui")):
                continue
            schema = mapping(tool.get("input_schema"))
            properties = mapping(schema.get("properties"))
            required = sequence(schema.get("required"))
            key = next((k for k in ("query", "keyword", "search")
                        if mapping(properties.get(k)).get("type") == "string" and all(r == k for r in required)), "")
            if required and not key:
                continue
            found.append((not bool(key), name, key))
        if not found:
            return []
        _, name, key = min(found)
        argument = candidate.extracted_query or text
        if sensitive(argument, config):
            return []
        try:
            reply = await asyncio.wait_for(self.tools.invoke(ctx, ToolInvocationPlan(
                plugin.plugin_id, name, {key: argument} if key else {}, "Read-only search",
            )), 1.2)
        except Exception:
            return []
        if getattr(reply, "error", None):
            return []
        output = getattr(reply, "output", reply)
        rows = output if isinstance(output, list) else mapping(output).get("items") or mapping(output).get("results")
        items = []
        for row in sequence(rows)[:12]:
            data = mapping(row)
            title = string(data.get("title") or data.get("name") or row)
            description = string(data.get("description") or data.get("snippet"))
            url = string(data.get("url") or data.get("link"))
            if (not title or any(sensitive(value, config) for value in (title, description, url))
                    or not is_url(url) and plugin.primary_trigger in {"", "*"}):
                continue
            items.append((title[:150], description[:250], url if is_url(url) else ""))
        if not items:
            return []
        request = DecisionRequest(text, normalized(text), catalog, config.effective_model, config.api_base_url,
                                  config.api_key, subq_api_key=config.subq_api_key,
                                  subq_model=config.effective_subq_model, subq_base_url=config.subq_base_url)
        scores = {}
        if config.share_context and len(items) > 1 and not self.engine.cooldown_remaining("subq"):
            scorer = self.engine.registry.get("subq")
            scores = await scorer.score_items(request, [f"{a} — {b}" for a, b, _ in items], timeout_sec=0.7)
        tokens = matching_tokens(text)
        ranks = sorted(range(len(items)), key=lambda index: (
            scores.get(index, 0.0), len(tokens & matching_tokens(" ".join(items[index][:2]))),
        ), reverse=True)
        t = UI_TEXT[self._locale]
        results = []
        for index in ranks[:3]:
            title, description, url = items[index]
            if url:
                async def open_url(action_ctx: Context, url: str = url) -> None:
                    import webbrowser
                    await asyncio.to_thread(webbrowser.open, url)
                action = self._action(ctx, t["open_item"], open_url, default=True, keep_open=False)
            else:
                action = self._jump(ctx, t["open_item"], plugin.build_target_query(title, candidate.preferred_trigger))
            results.append(Result(id=digest(f"{query.id}:{plugin.plugin_id}:{index}:{title}"),
                                  title=title, sub_title=description, score=max(2, round(candidate.probability * 1000) - 1),
                                  icon=self._result_icon(plugin, config), actions=[action]))
        return results

    def _render(self, ctx: Context, query: Query, text: str, catalog: PluginCatalogSnapshot,
                config: RouterConfig, decision: DecisionResult, *, context: QueryContextSnapshot | None = None,
                global_query: bool = False) -> list[Result]:
        if decision.provider_name in {"fast-trigger", "fast-rule"}:
            self.engine.stats["fast_hits"] += 1
        threshold = config.confidence_threshold
        candidates = decision.candidates
        probabilities = sorted((candidate.probability for candidate in candidates), reverse=True)
        best = probabilities[0] if probabilities else 0.0
        second = probabilities[1] if len(probabilities) > 1 else 0.0
        split = (best >= max(0.18, threshold * 0.5) and second >= max(0.12, best * 0.5)
                 and best + second >= max(threshold, 0.50) and decision.none_prob < 0.35)
        notices = []
        cap = config.max_recommendations
        if global_query:
            split = best >= 0.25 and best + second >= 0.65 and decision.none_prob < 0.25
            if decision.none_won or (best < max(threshold, 0.50) and not split):
                return []
            cap = 1 if best >= 0.85 and best - second >= 0.40 else min(cap, 3)
        if decision.provider_name in {"local", "selection"}:
            shown = candidates[:cap]
        elif not decision.none_won and (best >= threshold or split or global_query):
            if best >= 0.80 and second < 0.20:
                floor = max(0.15, best * 0.35)
            elif best < 0.75 or best - second <= 0.25 or split:
                floor = max(0.10, best * 0.28)
            else:
                floor = max(0.18, best * 0.45)
            shown = [replace(c, below_threshold=False) for c in candidates if c.probability >= floor][:cap]
        else:
            shown = [replace(c, below_threshold=True) for c in candidates[:min(2, cap)]]
            t = UI_TEXT[self._locale]
            detail = t["none_detail"] if decision.none_won else t["low_detail"]
            notices.append(self._notice(ctx, "low", t["low_title"].format(threshold=threshold), detail, score=1))
        cache_key = None
        if decision.provider_name not in {"fast-trigger", "fast-rule", "selection", "local"}:
            cache_key = self.engine.cache_key(text, catalog, config, context)
        results = [
            self._render_candidate(ctx, query, config, decision, candidate, candidates, shown, cache_key,
                                   split_note=split and best < threshold, text=text, context=context)
            for candidate in shown
        ]
        if global_query:
            previous = 191
            for row, candidate in zip(results, shown, strict=True):
                row.group = UI_TEXT[self._locale]["router_group"]
                row.group_score = 100 if best >= 0.70 else 50
                row.score = max(75, min(previous - 1, 190, 90 + round(candidate.probability * 90)))
                previous = row.score
        else:
            slots = sorted((row.score for row in results), reverse=True)
            previous = max(slots, default=0) + len(results) + 2
            for index, (row, slot) in enumerate(zip(results, slots, strict=True)):
                minimum = len(results) - index + 1
                row.score = max(minimum, min(previous - 1, slot))
                previous = row.score
        return results + notices

    def _render_candidate(self, ctx: Context, query: Query, config: RouterConfig, decision: DecisionResult,
                          candidate: RouteCandidate, ranked: list[RouteCandidate], shown: list[RouteCandidate],
                          cache_key: CacheKey | None, *, split_note: bool = False,
                          text: str = "", context: QueryContextSnapshot | None = None) -> Result:
        t = UI_TEXT[self._locale]
        plugin = candidate.plugin
        name = config.redact(plugin.name)
        target = (plugin.build_target_query("", candidate.preferred_trigger)
                  if sensitive(candidate.target_query, config) else config.redact(candidate.target_query))
        score_label = f"{candidate.probability:.0%}"
        warning = candidate.below_threshold or decision.none_won
        subtitle = ""
        if candidate.is_fallback:
            subtitle = t["local_prefix"].rstrip(" ·")
        elif warning:
            subtitle = t["low_conf_prefix"].rstrip(" ·")
        if warning or candidate.is_fallback:
            category = ResultTailTextCategory.WARNING
        elif candidate.probability >= 0.75:
            category = ResultTailTextCategory.SUCCESS
        else:
            category = ResultTailTextCategory.DEFAULT
        tails = [ResultTail(type=ResultTailType.TEXT, text=score_label, text_category=category)]
        if candidate.context_badge in {"page", "clipboard", "selection"}:
            tails.append(ResultTail(type=ResultTailType.TEXT, text=t["ctx_" + candidate.context_badge]))
        if decision.provider_name == "selection":
            tails = [ResultTail(type=ResultTailType.TEXT, text=t["ctx_selection"])]

        preview = WoxPreview()
        if config.show_preview:
            timing = t["cached"] if decision.cached else f"{int(decision.latency_ms)}ms"

            def preview_text(value: str) -> str:
                return "" if sensitive(value, config) else markdown_text(config.redact(value))

            preview_lines = [
                f"### {preview_text(name)}",
                "",
                f"- {t['target_label']} {preview_text(target) or t['open']}",
                f"- {t['param_label']} {preview_text(candidate.extracted_query) or t['empty']}",
                f"- {t['provider']} {preview_text(decision.provider_name)} · {preview_text(decision.model) or t['local_matching']} · {timing}",
                f"- {t['confidence']} {score_label}",
            ]
            if decision.degraded_note:
                note_key = {"choice-only fallback": "choice_only", "Local keyword match": "local_note"}.get(decision.degraded_note)
                preview_lines.append(f"- {preview_text(t.get(note_key or decision.degraded_note, decision.degraded_note))}")
            if split_note:
                preview_lines.append(f"- {t['split_note']}")
            if decision.none_won:
                preview_lines.append(f"- {t['none_detail']}")
            if ranked:
                heading = t["local_scores"] if candidate.is_fallback else t["probabilities"]
                preview_lines.extend(["", f"**{heading}**"])
                preview_lines.extend(f"- {preview_text(item.plugin.name)} · {item.probability:.0%}" for item in ranked[:5])
            preview = WoxPreview(preview_type=WoxPreviewType.MARKDOWN, preview_data="\n".join(preview_lines))

        async def copy(action_ctx: Context) -> None:
            await self.api.copy(action_ctx, CopyParams(type=CopyType.TEXT, text=target))

        async def reroute(action_ctx: Context) -> None:
            if cache_key is not None:
                self.engine.discard(cache_key)
                if not (context and (context.cue or context.is_selection)) and not context_cue(text):
                    self.engine.templates.discard_matching(text, decision.template_key)
                    await self.engine.templates.flush()
                await self.engine.cache.flush()
                await self.api.refresh_query(action_ctx, RefreshQueryParam())

        async def jump(action_ctx: Context) -> None:
            await self.executor.execute(action_ctx, target)
            peers = [rival.plugin.plugin_id for rival in shown if rival.plugin.plugin_id != plugin.plugin_id]
            self.preferences.record_choice(plugin.plugin_id, peers, text, context.app_family if context else "other")
            await self.preferences.flush()

        actions = [
            self._action(ctx, t["jump"].format(name=name), jump, default=True),
            self._jump(ctx, t["open_without"].format(name=name),
                       config.redact(plugin.build_target_query("", candidate.preferred_trigger)), default=False),
            self._action(ctx, t["copy"], copy, keep_open=False),
        ]
        if cache_key is not None:
            actions.append(self._action(ctx, t["reroute"], reroute, hotkey="ctrl+o"))
        return Result(
            id=digest(f"{query.id}:{plugin.plugin_id}"), title=f"{name} → {target.strip() or t['open']}",
            sub_title=subtitle, icon=self._result_icon(plugin, config),
            score=max(10, round(candidate.probability * 1000)), tails=tails,
            preview=preview,
            actions=actions,
        )


plugin = DecisionRouterPlugin()
