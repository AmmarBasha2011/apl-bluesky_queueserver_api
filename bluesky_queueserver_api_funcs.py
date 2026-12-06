"""مولّد تلقائياً — مكتبة bluesky_queueserver_api لـ APL.

مكتبة bluesky_queueserver_api للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bluesky_queueserver_api، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BLUESKY_QUEUESERVER_API_FUNCS = {
    "بلويسكي_كويويسيرفير_ابي_ابي_أساس_API_أساس": "bluesky_queueserver_api.api_base.API_Base",
    "بلويسكي_كويويسيرفير_ابي_ابي_أساس_API_أساس_جلب_افتراضي_قفل_مفتاح": "bluesky_queueserver_api.api_base.API_Base.get_default_lock_key",
    "بلويسكي_كويويسيرفير_ابي_ابي_أساس_API_أساس_ضبط_افتراضي_قفل_مفتاح": "bluesky_queueserver_api.api_base.API_Base.set_default_lock_key",
    "بلويسكي_كويويسيرفير_ابي_ابي_أساس_API_أساس_ضبط_وسير_اسم_إلى_لوجين_اسم": "bluesky_queueserver_api.api_base.API_Base.set_user_name_to_login_name",
    "بلويسكي_كويويسيرفير_ابي_ابي_أساس_انتظار_كانسيل_خطأ": "bluesky_queueserver_api.api_base.WaitCancelError",
    "بلويسكي_كويويسيرفير_ابي_ابي_أساس_انتظار_مهلة_خطأ": "bluesky_queueserver_api.api_base.WaitTimeoutError",
    "بلويسكي_كويويسيرفير_ابي_ابي_أساس_انتظار_مونيتور": "bluesky_queueserver_api.api_base.WaitMonitor",
    "بلويسكي_كويويسيرفير_ابي_ابي_أساس_انتظار_مونيتور_أضف_كانسيل_رد_نداء": "bluesky_queueserver_api.api_base.WaitMonitor.add_cancel_callback",
    "بلويسكي_كويويسيرفير_ابي_ابي_أساس_انتظار_مونيتور_ضبط_مهلة": "bluesky_queueserver_api.api_base.WaitMonitor.set_timeout",
    "بلويسكي_كويويسيرفير_ابي_ابي_أساس_انتظار_مونيتور_كانسيل": "bluesky_queueserver_api.api_base.WaitMonitor.cancel",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين": "bluesky_queueserver_api.api_async.API_Async_Mixin",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_إعداد_جلب": "bluesky_queueserver_api.api_async.API_Async_Mixin.config_get",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_انتظار_فور_شرط": "bluesky_queueserver_api.api_async.API_Async_Mixin.wait_for_condition",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_انتظار_فور_كومبليتيد_تاسك": "bluesky_queueserver_api.api_async.API_Async_Mixin.wait_for_completed_task",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_انتظار_فور_يدل": "bluesky_queueserver_api.api_async.API_Async_Mixin.wait_for_idle",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_انتظار_فور_يدل_ور_باوسيد": "bluesky_queueserver_api.api_async.API_Async_Mixin.wait_for_idle_or_paused",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_انتظار_فور_يدل_ور_رونينج": "bluesky_queueserver_api.api_async.API_Async_Mixin.wait_for_idle_or_running",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_بلانس_الويد": "bluesky_queueserver_api.api_async.API_Async_Mixin.plans_allowed",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_بلانس_يكسيستينج": "bluesky_queueserver_api.api_async.API_Async_Mixin.plans_existing",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_بيرميسيونس_جلب": "bluesky_queueserver_api.api_async.API_Async_Mixin.permissions_get",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_بيرميسيونس_ريلود": "bluesky_queueserver_api.api_async.API_Async_Mixin.permissions_reload",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_بيرميسيونس_ضبط": "bluesky_queueserver_api.api_async.API_Async_Mixin.permissions_set",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_بينج": "bluesky_queueserver_api.api_async.API_Async_Mixin.ping",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_تاسك_ستاتوس": "bluesky_queueserver_api.api_async.API_Async_Mixin.task_status",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_تاسك_نتيجة": "bluesky_queueserver_api.api_async.API_Async_Mixin.task_result",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_ديفيسيس_الويد": "bluesky_queueserver_api.api_async.API_Async_Mixin.devices_allowed",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_ديفيسيس_يكسيستينج": "bluesky_queueserver_api.api_async.API_Async_Mixin.devices_existing",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_ري_إيقاف": "bluesky_queueserver_api.api_async.API_Async_Mixin.re_stop",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_ري_ابورت": "bluesky_queueserver_api.api_async.API_Async_Mixin.re_abort",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_ري_باوس": "bluesky_queueserver_api.api_async.API_Async_Mixin.re_pause",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_ري_رونس": "bluesky_queueserver_api.api_async.API_Async_Mixin.re_runs",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_ري_ريسوم": "bluesky_queueserver_api.api_async.API_Async_Mixin.re_resume",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_ري_ميتاداتا": "bluesky_queueserver_api.api_async.API_Async_Mixin.re_metadata",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_ري_هالت": "bluesky_queueserver_api.api_async.API_Async_Mixin.re_halt",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_ستاتوس": "bluesky_queueserver_api.api_async.API_Async_Mixin.status",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_سكريبت_وبلود": "bluesky_queueserver_api.api_async.API_Async_Mixin.script_upload",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_عنصر_أضف": "bluesky_queueserver_api.api_async.API_Async_Mixin.item_add",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_عنصر_أضف_باتش": "bluesky_queueserver_api.api_async.API_Async_Mixin.item_add_batch",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_عنصر_احذف": "bluesky_queueserver_api.api_async.API_Async_Mixin.item_remove",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_عنصر_احذف_باتش": "bluesky_queueserver_api.api_async.API_Async_Mixin.item_remove_batch",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_عنصر_جلب": "bluesky_queueserver_api.api_async.API_Async_Mixin.item_get",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_عنصر_حدّث": "bluesky_queueserver_api.api_async.API_Async_Mixin.item_update",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_عنصر_موف": "bluesky_queueserver_api.api_async.API_Async_Mixin.item_move",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_عنصر_موف_باتش": "bluesky_queueserver_api.api_async.API_Async_Mixin.item_move_batch",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_عنصر_يكسيكوت": "bluesky_queueserver_api.api_async.API_Async_Mixin.item_execute",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_فونكتيون_يكسيكوت": "bluesky_queueserver_api.api_async.API_Async_Mixin.function_execute",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_قفل": "bluesky_queueserver_api.api_async.API_Async_Mixin.lock",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_قفل_كل": "bluesky_queueserver_api.api_async.API_Async_Mixin.lock_all",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_قفل_كويوي": "bluesky_queueserver_api.api_async.API_Async_Mixin.lock_queue",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_قفل_معلومات": "bluesky_queueserver_api.api_async.API_Async_Mixin.lock_info",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_قفل_ينفيرونمينت": "bluesky_queueserver_api.api_async.API_Async_Mixin.lock_environment",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_كويوي_إيقاف": "bluesky_queueserver_api.api_async.API_Async_Mixin.queue_stop",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_كويوي_إيقاف_كانسيل": "bluesky_queueserver_api.api_async.API_Async_Mixin.queue_stop_cancel",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_كويوي_امسح": "bluesky_queueserver_api.api_async.API_Async_Mixin.queue_clear",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_كويوي_اوتوستارت": "bluesky_queueserver_api.api_async.API_Async_Mixin.queue_autostart",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_كويوي_بدء": "bluesky_queueserver_api.api_async.API_Async_Mixin.queue_start",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_كويوي_جلب": "bluesky_queueserver_api.api_async.API_Async_Mixin.queue_get",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_كويوي_نمط_ضبط": "bluesky_queueserver_api.api_async.API_Async_Mixin.queue_mode_set",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_كيرنيل_ينتيروبت": "bluesky_queueserver_api.api_async.API_Async_Mixin.kernel_interrupt",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_هيستوري_امسح": "bluesky_queueserver_api.api_async.API_Async_Mixin.history_clear",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_هيستوري_جلب": "bluesky_queueserver_api.api_async.API_Async_Mixin.history_get",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_ونلوك": "bluesky_queueserver_api.api_async.API_Async_Mixin.unlock",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_ينفيرونمينت_أغلق": "bluesky_queueserver_api.api_async.API_Async_Mixin.environment_close",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_ينفيرونمينت_افتح": "bluesky_queueserver_api.api_async.API_Async_Mixin.environment_open",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_ينفيرونمينت_حدّث": "bluesky_queueserver_api.api_async.API_Async_Mixin.environment_update",
    "بلويسكي_كويويسيرفير_ابي_ابي_اسينك_API_اسينك_ميكسين_ينفيرونمينت_ديستروي": "bluesky_queueserver_api.api_async.API_Async_Mixin.environment_destroy",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين": "bluesky_queueserver_api.api_threads.API_Threads_Mixin",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_إعداد_جلب": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.config_get",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_انتظار_فور_شرط": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.wait_for_condition",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_انتظار_فور_كومبليتيد_تاسك": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.wait_for_completed_task",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_انتظار_فور_يدل": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.wait_for_idle",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_انتظار_فور_يدل_ور_باوسيد": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.wait_for_idle_or_paused",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_انتظار_فور_يدل_ور_رونينج": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.wait_for_idle_or_running",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_بلانس_الويد": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.plans_allowed",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_بلانس_يكسيستينج": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.plans_existing",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_بيرميسيونس_جلب": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.permissions_get",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_بيرميسيونس_ريلود": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.permissions_reload",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_بيرميسيونس_ضبط": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.permissions_set",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_بينج": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.ping",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_تاسك_ستاتوس": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.task_status",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_تاسك_نتيجة": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.task_result",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_ديفيسيس_الويد": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.devices_allowed",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_ديفيسيس_يكسيستينج": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.devices_existing",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_ري_إيقاف": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.re_stop",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_ري_ابورت": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.re_abort",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_ري_باوس": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.re_pause",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_ري_رونس": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.re_runs",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_ري_ريسوم": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.re_resume",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_ري_ميتاداتا": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.re_metadata",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_ري_هالت": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.re_halt",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_ستاتوس": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.status",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_سكريبت_وبلود": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.script_upload",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_عنصر_أضف": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.item_add",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_عنصر_أضف_باتش": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.item_add_batch",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_عنصر_احذف": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.item_remove",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_عنصر_احذف_باتش": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.item_remove_batch",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_عنصر_جلب": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.item_get",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_عنصر_حدّث": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.item_update",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_عنصر_موف": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.item_move",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_عنصر_موف_باتش": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.item_move_batch",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_عنصر_يكسيكوت": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.item_execute",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_فونكتيون_يكسيكوت": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.function_execute",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_قفل": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.lock",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_قفل_كل": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.lock_all",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_قفل_كويوي": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.lock_queue",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_قفل_معلومات": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.lock_info",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_قفل_ينفيرونمينت": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.lock_environment",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_كويوي_إيقاف": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.queue_stop",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_كويوي_إيقاف_كانسيل": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.queue_stop_cancel",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_كويوي_امسح": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.queue_clear",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_كويوي_اوتوستارت": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.queue_autostart",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_كويوي_بدء": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.queue_start",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_كويوي_جلب": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.queue_get",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_كويوي_نمط_ضبط": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.queue_mode_set",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_كيرنيل_ينتيروبت": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.kernel_interrupt",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_هيستوري_امسح": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.history_clear",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_هيستوري_جلب": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.history_get",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_ونلوك": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.unlock",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_ينفيرونمينت_أغلق": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.environment_close",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_ينفيرونمينت_افتح": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.environment_open",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_ينفيرونمينت_حدّث": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.environment_update",
    "بلويسكي_كويويسيرفير_ابي_ابي_ثريدس_API_ثريدس_ميكسين_ينفيرونمينت_ديستروي": "bluesky_queueserver_api.api_threads.API_Threads_Mixin.environment_destroy",
    "بلويسكي_كويويسيرفير_ابي_زمق_RE_ماناجير_API": "bluesky_queueserver_api.zmq.REManagerAPI",
    "بلويسكي_كويويسيرفير_ابي_زمق_يو_RE_ماناجير_API": "bluesky_queueserver_api.zmq.aio.REManagerAPI",
    "بلويسكي_كويويسيرفير_ابي_سيستيم_معلومات_مونيتور_سيستيم_معلومات_مونيتور_HTTP_اسينك": "bluesky_queueserver_api.system_info_monitor.SystemInfoMonitor_HTTP_Async",
    "بلويسكي_كويويسيرفير_ابي_سيستيم_معلومات_مونيتور_سيستيم_معلومات_مونيتور_HTTP_ثريدس": "bluesky_queueserver_api.system_info_monitor.SystemInfoMonitor_HTTP_Threads",
    "بلويسكي_كويويسيرفير_ابي_سيستيم_معلومات_مونيتور_سيستيم_معلومات_مونيتور_ZMQ_اسينك": "bluesky_queueserver_api.system_info_monitor.SystemInfoMonitor_ZMQ_Async",
    "بلويسكي_كويويسيرفير_ابي_سيستيم_معلومات_مونيتور_سيستيم_معلومات_مونيتور_ZMQ_ثريدس": "bluesky_queueserver_api.system_info_monitor.SystemInfoMonitor_ZMQ_Threads",
    "بلويسكي_كويويسيرفير_ابي_عنصر_B_بلان": "bluesky_queueserver_api.item.BPlan",
    "بلويسكي_كويويسيرفير_ابي_عنصر_B_عنصر": "bluesky_queueserver_api.item.BItem",
    "بلويسكي_كويويسيرفير_ابي_عنصر_B_عنصر_إلى_قاموس": "bluesky_queueserver_api.item.BItem.to_dict",
    "بلويسكي_كويويسيرفير_ابي_عنصر_B_عنصر_فروم_قاموس": "bluesky_queueserver_api.item.BItem.from_dict",
    "بلويسكي_كويويسيرفير_ابي_عنصر_B_فونك": "bluesky_queueserver_api.item.BFunc",
    "بلويسكي_كويويسيرفير_ابي_عنصر_B_ينست": "bluesky_queueserver_api.item.BInst",
    "بلويسكي_كويويسيرفير_ابي_كوم_أساس_HTTP_ريكويست_خطأ": "bluesky_queueserver_api.comm_base.HTTPRequestError",
    "بلويسكي_كويويسيرفير_ابي_كوم_أساس_HTTP_سيرفير_خطأ": "bluesky_queueserver_api.comm_base.HTTPServerError",
    "بلويسكي_كويويسيرفير_ابي_كوم_أساس_HTTP_كلينت_خطأ": "bluesky_queueserver_api.comm_base.HTTPClientError",
    "بلويسكي_كويويسيرفير_ابي_كوم_أساس_اوثوريزاتيون_ميثودس": "bluesky_queueserver_api.comm_base.AuthorizationMethods",
    "بلويسكي_كويويسيرفير_ابي_كوم_أساس_بروتوكولس": "bluesky_queueserver_api.comm_base.Protocols",
    "بلويسكي_كويويسيرفير_ابي_كوم_أساس_ري_ماناجير_API_HTTP_أساس": "bluesky_queueserver_api.comm_base.ReManagerAPI_HTTP_Base",
    "بلويسكي_كويويسيرفير_ابي_كوم_أساس_ري_ماناجير_API_HTTP_أساس_ضبط_اوثوريزاتيون_مفتاح": "bluesky_queueserver_api.comm_base.ReManagerAPI_HTTP_Base.set_authorization_key",
    "بلويسكي_كويويسيرفير_ابي_كوم_أساس_ري_ماناجير_API_ZMQ_أساس": "bluesky_queueserver_api.comm_base.ReManagerAPI_ZMQ_Base",
    "بلويسكي_كويويسيرفير_ابي_كوم_أساس_ري_ماناجير_API_أساس": "bluesky_queueserver_api.comm_base.ReManagerAPI_Base",
    "بلويسكي_كويويسيرفير_ابي_كوم_أساس_ريكويست_باراميتير_خطأ": "bluesky_queueserver_api.comm_base.RequestParameterError",
    "بلويسكي_كويويسيرفير_ابي_كوم_أساس_ريكويست_فيليد_خطأ": "bluesky_queueserver_api.comm_base.RequestFailedError",
    "بلويسكي_كويويسيرفير_ابي_كوم_أساس_ريكويست_مهلة_خطأ": "bluesky_queueserver_api.comm_base.RequestTimeoutError",
    "بلويسكي_كويويسيرفير_ابي_كوم_اسينك_ري_ماناجير_كوم_HTTP_اسينك": "bluesky_queueserver_api.comm_async.ReManagerComm_HTTP_Async",
    "بلويسكي_كويويسيرفير_ابي_كوم_اسينك_ري_ماناجير_كوم_HTTP_اسينك_أغلق": "bluesky_queueserver_api.comm_async.ReManagerComm_HTTP_Async.close",
    "بلويسكي_كويويسيرفير_ابي_كوم_اسينك_ري_ماناجير_كوم_HTTP_اسينك_ابي_سكوبيس": "bluesky_queueserver_api.comm_async.ReManagerComm_HTTP_Async.api_scopes",
    "بلويسكي_كويويسيرفير_ابي_كوم_اسينك_ري_ماناجير_كوم_HTTP_اسينك_ابيكي_احذف": "bluesky_queueserver_api.comm_async.ReManagerComm_HTTP_Async.apikey_delete",
    "بلويسكي_كويويسيرفير_ابي_كوم_اسينك_ري_ماناجير_كوم_HTTP_اسينك_ابيكي_جديد": "bluesky_queueserver_api.comm_async.ReManagerComm_HTTP_Async.apikey_new",
    "بلويسكي_كويويسيرفير_ابي_كوم_اسينك_ري_ماناجير_كوم_HTTP_اسينك_ابيكي_معلومات": "bluesky_queueserver_api.comm_async.ReManagerComm_HTTP_Async.apikey_info",
    "بلويسكي_كويويسيرفير_ابي_كوم_اسينك_ري_ماناجير_كوم_HTTP_اسينك_برينسيبال_معلومات": "bluesky_queueserver_api.comm_async.ReManagerComm_HTTP_Async.principal_info",
    "بلويسكي_كويويسيرفير_ابي_كوم_اسينك_ري_ماناجير_كوم_HTTP_اسينك_سيسيون_ريفريش": "bluesky_queueserver_api.comm_async.ReManagerComm_HTTP_Async.session_refresh",
    "بلويسكي_كويويسيرفير_ابي_كوم_اسينك_ري_ماناجير_كوم_HTTP_اسينك_سيسيون_ريفوك": "bluesky_queueserver_api.comm_async.ReManagerComm_HTTP_Async.session_revoke",
    "بلويسكي_كويويسيرفير_ابي_كوم_اسينك_ري_ماناجير_كوم_HTTP_اسينك_سيند_ريكويست": "bluesky_queueserver_api.comm_async.ReManagerComm_HTTP_Async.send_request",
    "بلويسكي_كويويسيرفير_ابي_كوم_اسينك_ري_ماناجير_كوم_HTTP_اسينك_لوجاوت": "bluesky_queueserver_api.comm_async.ReManagerComm_HTTP_Async.logout",
    "بلويسكي_كويويسيرفير_ابي_كوم_اسينك_ري_ماناجير_كوم_HTTP_اسينك_لوجين": "bluesky_queueserver_api.comm_async.ReManagerComm_HTTP_Async.login",
    "بلويسكي_كويويسيرفير_ابي_كوم_اسينك_ري_ماناجير_كوم_HTTP_اسينك_وهومي": "bluesky_queueserver_api.comm_async.ReManagerComm_HTTP_Async.whoami",
    "بلويسكي_كويويسيرفير_ابي_كوم_اسينك_ري_ماناجير_كوم_ZMQ_اسينك": "bluesky_queueserver_api.comm_async.ReManagerComm_ZMQ_Async",
    "بلويسكي_كويويسيرفير_ابي_كوم_اسينك_ري_ماناجير_كوم_ZMQ_اسينك_أغلق": "bluesky_queueserver_api.comm_async.ReManagerComm_ZMQ_Async.close",
    "بلويسكي_كويويسيرفير_ابي_كوم_اسينك_ري_ماناجير_كوم_ZMQ_اسينك_سيند_ريكويست": "bluesky_queueserver_api.comm_async.ReManagerComm_ZMQ_Async.send_request",
    "بلويسكي_كويويسيرفير_ابي_كوم_ثريدس_ري_ماناجير_كوم_HTTP_ثريدس": "bluesky_queueserver_api.comm_threads.ReManagerComm_HTTP_Threads",
    "بلويسكي_كويويسيرفير_ابي_كوم_ثريدس_ري_ماناجير_كوم_HTTP_ثريدس_أغلق": "bluesky_queueserver_api.comm_threads.ReManagerComm_HTTP_Threads.close",
    "بلويسكي_كويويسيرفير_ابي_كوم_ثريدس_ري_ماناجير_كوم_HTTP_ثريدس_ابي_سكوبيس": "bluesky_queueserver_api.comm_threads.ReManagerComm_HTTP_Threads.api_scopes",
    "بلويسكي_كويويسيرفير_ابي_كوم_ثريدس_ري_ماناجير_كوم_HTTP_ثريدس_ابيكي_احذف": "bluesky_queueserver_api.comm_threads.ReManagerComm_HTTP_Threads.apikey_delete",
    "بلويسكي_كويويسيرفير_ابي_كوم_ثريدس_ري_ماناجير_كوم_HTTP_ثريدس_ابيكي_جديد": "bluesky_queueserver_api.comm_threads.ReManagerComm_HTTP_Threads.apikey_new",
    "بلويسكي_كويويسيرفير_ابي_كوم_ثريدس_ري_ماناجير_كوم_HTTP_ثريدس_ابيكي_معلومات": "bluesky_queueserver_api.comm_threads.ReManagerComm_HTTP_Threads.apikey_info",
    "بلويسكي_كويويسيرفير_ابي_كوم_ثريدس_ري_ماناجير_كوم_HTTP_ثريدس_برينسيبال_معلومات": "bluesky_queueserver_api.comm_threads.ReManagerComm_HTTP_Threads.principal_info",
    "بلويسكي_كويويسيرفير_ابي_كوم_ثريدس_ري_ماناجير_كوم_HTTP_ثريدس_سيسيون_ريفريش": "bluesky_queueserver_api.comm_threads.ReManagerComm_HTTP_Threads.session_refresh",
    "بلويسكي_كويويسيرفير_ابي_كوم_ثريدس_ري_ماناجير_كوم_HTTP_ثريدس_سيسيون_ريفوك": "bluesky_queueserver_api.comm_threads.ReManagerComm_HTTP_Threads.session_revoke",
    "بلويسكي_كويويسيرفير_ابي_كوم_ثريدس_ري_ماناجير_كوم_HTTP_ثريدس_سيند_ريكويست": "bluesky_queueserver_api.comm_threads.ReManagerComm_HTTP_Threads.send_request",
    "بلويسكي_كويويسيرفير_ابي_كوم_ثريدس_ري_ماناجير_كوم_HTTP_ثريدس_لوجاوت": "bluesky_queueserver_api.comm_threads.ReManagerComm_HTTP_Threads.logout",
    "بلويسكي_كويويسيرفير_ابي_كوم_ثريدس_ري_ماناجير_كوم_HTTP_ثريدس_لوجين": "bluesky_queueserver_api.comm_threads.ReManagerComm_HTTP_Threads.login",
    "بلويسكي_كويويسيرفير_ابي_كوم_ثريدس_ري_ماناجير_كوم_HTTP_ثريدس_وهومي": "bluesky_queueserver_api.comm_threads.ReManagerComm_HTTP_Threads.whoami",
    "بلويسكي_كويويسيرفير_ابي_كوم_ثريدس_ري_ماناجير_كوم_ZMQ_ثريدس": "bluesky_queueserver_api.comm_threads.ReManagerComm_ZMQ_Threads",
    "بلويسكي_كويويسيرفير_ابي_كوم_ثريدس_ري_ماناجير_كوم_ZMQ_ثريدس_أغلق": "bluesky_queueserver_api.comm_threads.ReManagerComm_ZMQ_Threads.close",
    "بلويسكي_كويويسيرفير_ابي_كوم_ثريدس_ري_ماناجير_كوم_ZMQ_ثريدس_سيند_ريكويست": "bluesky_queueserver_api.comm_threads.ReManagerComm_ZMQ_Threads.send_request",
    "بلويسكي_كويويسيرفير_ابي_كونسول_مونيتور_كونسول_مونيتور_HTTP_اسينك": "bluesky_queueserver_api.console_monitor.ConsoleMonitor_HTTP_Async",
    "بلويسكي_كويويسيرفير_ابي_كونسول_مونيتور_كونسول_مونيتور_HTTP_ثريدس": "bluesky_queueserver_api.console_monitor.ConsoleMonitor_HTTP_Threads",
    "بلويسكي_كويويسيرفير_ابي_كونسول_مونيتور_كونسول_مونيتور_ZMQ_اسينك": "bluesky_queueserver_api.console_monitor.ConsoleMonitor_ZMQ_Async",
    "بلويسكي_كويويسيرفير_ابي_كونسول_مونيتور_كونسول_مونيتور_ZMQ_ثريدس": "bluesky_queueserver_api.console_monitor.ConsoleMonitor_ZMQ_Threads",
    "بلويسكي_كويويسيرفير_ابي_هتب_RE_ماناجير_API": "bluesky_queueserver_api.http.REManagerAPI",
    "بلويسكي_كويويسيرفير_ابي_هتب_يو_RE_ماناجير_API": "bluesky_queueserver_api.http.aio.REManagerAPI",
}

BLUESKY_QUEUESERVER_API_CONSTS = {
}

IMPORT_MODULES = ['bluesky_queueserver_api', 'bluesky_queueserver_api.api_async', 'bluesky_queueserver_api.api_base', 'bluesky_queueserver_api.api_threads', 'bluesky_queueserver_api.comm_async', 'bluesky_queueserver_api.comm_base', 'bluesky_queueserver_api.comm_threads', 'bluesky_queueserver_api.console_monitor', 'bluesky_queueserver_api.http', 'bluesky_queueserver_api.http.aio', 'bluesky_queueserver_api.item', 'bluesky_queueserver_api.system_info_monitor', 'bluesky_queueserver_api.zmq', 'bluesky_queueserver_api.zmq.aio']
IMPORT_CHECK = r"(?<![\w.])(?:bluesky_queueserver_api)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BLUESKY_QUEUESERVER_API_HELP = [
    "# bluesky_queueserver_api - مكتبة bluesky_queueserver_api للغة APL",
]

_BLUESKY_QUEUESERVER_API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bluesky_queueserver_api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BLUESKY_QUEUESERVER_API_CONSTS:
        return BLUESKY_QUEUESERVER_API_CONSTS[word]
    if word in BLUESKY_QUEUESERVER_API_FUNCS:
        return BLUESKY_QUEUESERVER_API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BLUESKY_QUEUESERVER_API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BLUESKY_QUEUESERVER_API_TOKEN.sub(_bluesky_queueserver_api_replace, text)
