"""PetEngine：主循环，整合所有系统"""
import time
import pygame

from core.config import Config
from core.event_bus import EventBus
from buddy.types import Buddy
from persistence.save_manager import SaveManager
from growth.system import GrowthSystem
from growth.formulas import level_xp, xp_from_interaction, xp_from_coding_minutes
from personality.engine import determine_personality
from personality.dialogue import get_dialogue
from render.sprite_renderer import SpriteRenderer
from render.animation import AnimationController, PetState
from render.particles import ParticleSystem
from render.effects import EffectsRenderer
from monitor.claude_monitor import ClaudeMonitor
from monitor.activity import ActivityDetector
from ui.pet_window import PetWindow
from ui.status_bar import StatusBar
from ui.speech_bubble import SpeechBubble
from ui.context_menu import ContextMenu
from ui.stats_panel import StatsPanel
from ui.collection import Collection


class PetEngine:
    def __init__(self):
        # Core
        self._config = Config()
        self._bus = EventBus()

        # Window — 极简尺寸 120x160
        self._window = PetWindow(width=120, height=160)

        # Pet
        user_id = self._config.get("pet", "user_id", default="default_user")
        if not user_id:
            user_id = "default_user"
        self._save_mgr = SaveManager(user_id)
        self._buddy = self._save_mgr.load_or_hatch()

        # Systems
        self._growth = GrowthSystem(self._bus)
        self._monitor = ClaudeMonitor(self._bus)
        self._activity = ActivityDetector(self._bus)

        # Render
        self._sprite_renderer = SpriteRenderer()
        self._animation = AnimationController()
        self._particles = ParticleSystem()
        self._effects = EffectsRenderer()

        # UI — 极简
        self._status_bar = StatusBar(width=110)
        self._speech_bubble = SpeechBubble(width=110)
        self._context_menu = ContextMenu()
        self._stats_panel = StatsPanel(width=110)
        self._collection = Collection(width=110, height=140)
        self._collection.discover(self._buddy.species)

        # State
        self._running = True
        self._last_save = time.time()
        self._last_xp_tick = time.time()
        self._last_dialogue = time.time()
        self._clock = pygame.time.Clock()

        # Event subscriptions
        self._bus.on("level_up", self._on_level_up)
        self._bus.on("pet_died", self._on_pet_died)
        self._bus.on("pet_fed", self._on_pet_fed)
        self._bus.on("claude_state_change", self._on_claude_state_change)
        self._bus.on("user_idle", self._on_user_idle)
        self._bus.on("user_active", self._on_user_active)

    def run(self):
        """主循环"""
        while self._running:
            dt = self._clock.tick(30) / 1000.0

            self._handle_events()
            self._update(dt)
            self._draw()

            # 30秒自动存档
            if time.time() - self._last_save > 30:
                self._save_mgr.save(self._buddy)
                self._last_save = time.time()

        self._save_mgr.save(self._buddy)
        pygame.quit()

    def _handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._running = False
                return

            # 右键菜单
            menu_result = self._context_menu.handle_event(event)
            if menu_result:
                self._handle_menu_action(menu_result)
                continue

            # 窗口拖动
            self._window.handle_event(event)

            # 点击宠物
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self._on_pet_click()
                elif event.button == 3:
                    self._context_menu.show(event.pos[0], event.pos[1])

    def _update(self, dt):
        self._animation.update(dt)
        self._growth.update_energy(self._buddy, dt)
        self._monitor.update(dt)
        self._activity.update(dt)
        self._particles.update(dt)
        self._effects.update(dt)

        # 编码 XP
        now = time.time()
        if not self._activity.is_idle and now - self._last_xp_tick > 600:
            self._growth.add_xp(self._buddy, xp_from_coding_minutes(10))
            self._last_xp_tick = now

        # 自动对话
        if now - self._last_dialogue > 30:
            self._check_dialogue_triggers()
            self._last_dialogue = now

        self._sync_animation_state()

    def _draw(self):
        self._window.clear()
        screen = self._window.screen
        w = self._window.width

        # 对话气泡（宠物上方）
        if self._speech_bubble.visible:
            self._speech_bubble.draw(screen, 5, 2)

        # 精灵（居中）
        sprite = self._sprite_renderer.render(
            self._buddy.species, "idle", self._animation.frame,
            rarity=self._buddy.rarity,
            eye_style=self._buddy.appearance.eye,
            hat_style=self._buddy.appearance.hat,
            shiny=self._buddy.appearance.shiny,
        )
        sx = (w - sprite.get_width()) // 2
        sy = 22
        screen.blit(sprite, (sx, sy))

        # 稀有度光效
        self._effects.draw_rarity_effects(
            screen, sx, sy, self._buddy.rarity,
            sprite.get_width(), sprite.get_height()
        )

        # 闪光
        if self._buddy.appearance.shiny:
            self._effects.draw_shiny_sparkle(
                screen, sx + sprite.get_width() // 2,
                sy + sprite.get_height() // 2
            )

        # 粒子
        self._particles.draw(screen)

        # 状态栏（底部）
        self._status_bar.draw(screen, self._buddy, x=5, y=75)

        # 右键菜单
        self._context_menu.draw(screen)

        # 属性面板
        self._stats_panel.draw(screen, self._buddy, x=5, y=90)

        # 图鉴
        self._collection.draw(screen)

        self._window.update()

    def _sync_animation_state(self):
        state_map = {
            "idle": PetState.IDLE,
            "working": PetState.THINKING,
            "waiting_approval": PetState.IDLE,
            "task_complete": PetState.CELEBRATING,
            "error": PetState.HUNGRY,
        }
        new_state = state_map.get(self._monitor.state, PetState.IDLE)
        if self._activity.is_idle:
            new_state = PetState.SLEEPING
        if self._growth.is_dead(self._buddy):
            new_state = PetState.HUNGRY
        self._animation.set_state(new_state)

    def _check_dialogue_triggers(self):
        if self._activity.is_idle and self._activity.idle_seconds > 300:
            self._speech_bubble.show(get_dialogue(self._buddy, "idle_long"))
        elif self._buddy.energy < 20:
            self._speech_bubble.show(get_dialogue(self._buddy, "hungry"))

    def _on_pet_click(self):
        self._growth.add_xp(self._buddy, xp_from_interaction())
        self._speech_bubble.show(get_dialogue(self._buddy, "clicked"))
        self._particles.emit_hearts(self._window.width // 2, 50)

    def _handle_menu_action(self, action: str):
        if action == "查看状态":
            self._stats_panel.toggle()
        elif action == "喂食":
            self._growth.feed(self._buddy, 20.0)
            self._speech_bubble.show(get_dialogue(self._buddy, "clicked"))
        elif action == "和我说话":
            self._speech_bubble.show(get_dialogue(self._buddy, "clicked"))
        elif action == "宠物图鉴":
            self._collection.show()
        elif action == "设置":
            pass
        elif action == "重新孵化":
            self._buddy = self._save_mgr.reset()
            self._collection.discover(self._buddy.species)

    def _on_level_up(self, data):
        self._particles.emit_stars(self._window.width // 2, 50)
        self._speech_bubble.show(get_dialogue(self._buddy, "level_up"))

    def _on_pet_died(self, data):
        self._buddy = self._save_mgr.reset()
        self._speech_bubble.show("我回来了！")

    def _on_pet_fed(self, data):
        self._particles.emit_hearts(self._window.width // 2, 50)

    def _on_claude_state_change(self, data):
        new_state = data.get("new", "")
        if new_state == "task_complete":
            self._particles.emit_confetti(self._window.width // 2, 50)
            self._speech_bubble.show(get_dialogue(self._buddy, "task_complete"))
        elif new_state == "error":
            self._speech_bubble.show(get_dialogue(self._buddy, "error"))

    def _on_user_idle(self, data):
        self._animation.set_state(PetState.SLEEPING)

    def _on_user_active(self, data):
        self._animation.set_state(PetState.IDLE)
