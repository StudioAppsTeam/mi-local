# Lovelace Cards para Air Fryer

Dos cards listas para copiar y pegar en el editor manual de HA. Requieren `custom:button-card` instalado via HACS.

---

## Card informativa (para el dashboard principal)

Se muestra cuando la freidora **no está en standby**: aparece durante la cocción, pausas, y también cuando está **sin conexión** (botón físico apagado). Al pulsar navega a `/lovelace/air-fryer`.

```yaml
type: conditional
conditions:
  - condition: state
    entity: sensor.air_fryer_estado
    state_not: standby
card:
  type: custom:button-card
  entity: sensor.air_fryer_estado
  name: Air Fryer
  icon: mdi:pot-steam
  show_state: true
  tap_action:
    action: navigate
    navigation_path: /lovelace/air-fryer
  state_display: |
    [[[
      const g = (id) => states[id]?.state ?? '—';
      const status = entity.state;

      if (status === 'unavailable') {
        return '<div style="margin-left:10px;">'
          + '<span style="font-size:12px;color:rgba(128,128,128,0.6);">Sin conexión — botón físico apagado</span>'
          + '</div>';
      }

      const statusMap = {
        shutdown:       { label: 'Apagando...',           color: 'rgba(128,128,128,1)'  },
        pause:          { label: 'Pausada',               color: 'rgba(255,200,60,1)'   },
        pause2:         { label: 'Pausada',               color: 'rgba(255,200,60,1)'   },
        appointment:    { label: 'Programada',            color: 'rgba(0,200,255,1)'    },
        cooking:        { label: 'Cocinando',             color: 'rgba(255,140,0,1)'    },
        preheat:        { label: 'Precalentando',         color: 'rgba(255,140,0,1)'    },
        preheatfinish:  { label: 'Lista para cocinar',    color: 'rgba(80,220,120,1)'   },
        preheatpause:   { label: 'Precal. pausado',       color: 'rgba(255,200,60,1)'   },
        cooked:         { label: 'Lista',                 color: 'rgba(80,220,120,1)'   },
        keepwarm:       { label: 'Manteniendo calor',     color: 'rgba(255,140,0,1)'    },
        keepwarmpause:  { label: 'Calor pausado',         color: 'rgba(255,200,60,1)'   },
        keepwarmfinish: { label: 'Calor finalizado',      color: 'rgba(80,220,120,1)'   },
        crispyroast:    { label: 'Asado crujiente',       color: 'rgba(255,140,0,1)'    },
        degrease:       { label: 'Desengrasando',         color: 'rgba(255,140,0,1)'    },
      };
      const si = statusMap[status] || { label: status, color: 'rgba(128,128,128,1)' };
      const isActive = ['cooking','preheat','crispyroast','degrease','keepwarm'].includes(status);
      const isDone   = ['cooked','preheatfinish','keepwarmfinish'].includes(status);
      const leftTime   = parseInt(g('sensor.air_fryer_tiempo_restante'))  || 0;
      const targetTime = parseInt(g('number.air_fryer_tiempo_objetivo'))   || 0;
      const temp       = g('sensor.air_fryer_temperatura_objetivo');
      const turnPot    = g('sensor.air_fryer_aviso_de_voltear');
      const progress   = (isActive && targetTime > 0)
        ? Math.min(100, Math.round(((targetTime - leftTime) / targetTime) * 100))
        : isDone ? 100 : 0;
      function fmtTime(mins) {
        const n = parseInt(mins);
        if (isNaN(n) || n <= 0) return '';
        const h = Math.floor(n / 60); const m = n % 60;
        return h > 0 ? h + 'h ' + m + 'min' : m + ' min';
      }
      const tempNum = parseFloat(temp);
      const tempLabel = isNaN(tempNum) ? '' : Math.round(tempNum) + ' °C';
      let out = '<div style="display:flex;align-items:center;justify-content:space-between;'
        + 'margin-left:10px;margin-bottom:5px;margin-right:4px;">'
        + '<span style="font-size:12px;color:var(--secondary-text-color);">' + si.label + '</span>'
        + '<span style="font-size:12px;font-weight:bold;color:' + si.color + ';">' + tempLabel + '</span>'
        + '</div>';
      if (isActive && targetTime > 0) {
        out += '<div style="margin-left:10px;margin-right:4px;height:8px;'
          + 'background:rgba(128,128,128,0.15);border-radius:6px;overflow:hidden;">'
          + '<div style="width:' + progress + '%;height:8px;background:' + si.color
          + ';border-radius:6px;box-shadow:0 0 6px ' + si.color + ';"></div></div>';
        const showTurnPot = turnPot === 'needed';
        out += '<div style="display:flex;justify-content:space-between;align-items:center;'
          + 'margin-left:10px;margin-right:4px;margin-top:4px;">'
          + (showTurnPot
              ? '<span style="font-size:11px;color:rgba(255,200,60,1);">⚠ Voltear comida</span>'
              : '<span style="font-size:11px;color:var(--secondary-text-color);">' + progress + '%</span>')
          + '<span style="font-size:11px;color:var(--secondary-text-color);">' + fmtTime(leftTime) + '</span>'
          + '</div>';
      }
      if (isDone) {
        out += '<div style="margin-left:10px;margin-right:4px;margin-top:4px;">'
          + '<span style="font-size:11px;color:' + si.color + ';">✓ La comida está lista</span></div>';
      }
      return out;
    ]]]
  styles:
    card:
      - border-radius: 12px
      - padding: 3% 4% 4% 4%
      - box-shadow: 0px 2px 6px rgba(0, 0, 0, 0.2)
      - background-color: var(--card-background-color)
    grid:
      - grid-template-areas: '"i n" "i s"'
      - grid-template-columns: 32px auto
      - align-items: center
    icon:
      - color: |
          [[[
            const s = entity.state;
            if (s === 'unavailable')                                                     return 'rgba(128,128,128,0.4)';
            if (['cooking','preheat','crispyroast','degrease','keepwarm'].includes(s))   return 'rgba(255,140,0,1)';
            if (['cooked','preheatfinish','keepwarmfinish'].includes(s))                 return 'rgba(80,220,120,1)';
            if (['pause','pause2','preheatpause','keepwarmpause'].includes(s))           return 'rgba(255,200,60,1)';
            if (s === 'appointment')                                                     return 'rgba(0,200,255,1)';
            return 'rgba(128,128,128,1)';
          ]]]
      - background-color: |
          [[[
            const s = entity.state;
            if (s === 'unavailable')                                                     return 'rgba(128,128,128,0.08)';
            if (['cooking','preheat','crispyroast','degrease','keepwarm'].includes(s))   return 'rgba(255,140,0,0.2)';
            if (['cooked','preheatfinish','keepwarmfinish'].includes(s))                 return 'rgba(80,220,120,0.2)';
            if (['pause','pause2','preheatpause','keepwarmpause'].includes(s))           return 'rgba(255,200,60,0.2)';
            if (s === 'appointment')                                                     return 'rgba(0,200,255,0.2)';
            return 'rgba(128,128,128,0.2)';
          ]]]
      - padding: 4px
      - border-radius: 50%
      - width: 26px
      - height: 26px
    name:
      - font-weight: bold
      - font-size: 15px
      - color: var(--primary-text-color)
      - justify-self: start
      - margin-left: 10px
    state:
      - justify-self: start
      - width: 100%
      - margin-top: 4px
```

---

## Card de control (para la vista `/lovelace/air-fryer`)

Muestra estado, temperatura, tiempo y botones de acción. Cuando la freidora está sin conexión los controles aparecen con opacidad reducida y se muestra el mensaje de desconexión.

```yaml
type: vertical-stack
cards:

  # ── Estado principal ──
  - type: custom:button-card
    entity: sensor.air_fryer_estado
    name: Air Fryer
    icon: mdi:pot-steam
    show_state: true
    state_display: |
      [[[
        const g = (id) => states[id]?.state ?? '—';
        const status = entity.state;

        if (status === 'unavailable') {
          return '<div style="margin-left:10px;">'
            + '<span style="font-size:12px;color:rgba(128,128,128,0.6);">Sin conexión — botón físico apagado</span>'
            + '</div>';
        }

        const statusMap = {
          shutdown:       { label: 'Apagando...',           color: 'rgba(128,128,128,1)'  },
          standby:        { label: 'En espera',             color: 'rgba(128,128,128,1)'  },
          pause:          { label: 'Pausada',               color: 'rgba(255,200,60,1)'   },
          pause2:         { label: 'Pausada',               color: 'rgba(255,200,60,1)'   },
          appointment:    { label: 'Programada',            color: 'rgba(0,200,255,1)'    },
          cooking:        { label: 'Cocinando',             color: 'rgba(255,140,0,1)'    },
          preheat:        { label: 'Precalentando',         color: 'rgba(255,140,0,1)'    },
          preheatfinish:  { label: 'Lista para cocinar',    color: 'rgba(80,220,120,1)'   },
          preheatpause:   { label: 'Precal. pausado',       color: 'rgba(255,200,60,1)'   },
          cooked:         { label: 'Lista',                 color: 'rgba(80,220,120,1)'   },
          keepwarm:       { label: 'Manteniendo calor',     color: 'rgba(255,140,0,1)'    },
          keepwarmpause:  { label: 'Calor pausado',         color: 'rgba(255,200,60,1)'   },
          keepwarmfinish: { label: 'Calor finalizado',      color: 'rgba(80,220,120,1)'   },
          crispyroast:    { label: 'Asado crujiente',       color: 'rgba(255,140,0,1)'    },
          degrease:       { label: 'Desengrasando',         color: 'rgba(255,140,0,1)'    },
        };
        const si = statusMap[status] || { label: status, color: 'rgba(128,128,128,1)' };
        const isActive = ['cooking','preheat','crispyroast','degrease','keepwarm'].includes(status);
        const isDone   = ['cooked','preheatfinish','keepwarmfinish'].includes(status);
        const leftTime   = parseInt(g('sensor.air_fryer_tiempo_restante'))  || 0;
        const targetTime = parseInt(g('number.air_fryer_tiempo_objetivo'))   || 0;
        const temp       = g('sensor.air_fryer_temperatura_objetivo');
        const turnPot    = g('sensor.air_fryer_aviso_de_voltear');
        const progress   = (isActive && targetTime > 0)
          ? Math.min(100, Math.round(((targetTime - leftTime) / targetTime) * 100))
          : isDone ? 100 : 0;
        function fmtTime(mins) {
          const n = parseInt(mins);
          if (isNaN(n) || n <= 0) return '';
          const h = Math.floor(n / 60); const m = n % 60;
          return h > 0 ? h + 'h ' + m + 'min' : m + ' min';
        }
        const tempNum = parseFloat(temp);
        const tempLabel = isNaN(tempNum) ? '' : Math.round(tempNum) + ' °C';
        let out = '<div style="display:flex;align-items:center;justify-content:space-between;margin-left:10px;margin-bottom:5px;margin-right:4px;">'
          + '<span style="font-size:12px;color:var(--secondary-text-color);">' + si.label + '</span>'
          + '<span style="font-size:12px;font-weight:bold;color:' + si.color + ';">' + tempLabel + '</span>'
          + '</div>';
        if (isActive && targetTime > 0) {
          out += '<div style="margin-left:10px;margin-right:4px;height:8px;background:rgba(128,128,128,0.15);border-radius:6px;overflow:hidden;">'
            + '<div style="width:' + progress + '%;height:8px;background:' + si.color + ';border-radius:6px;box-shadow:0 0 6px ' + si.color + ';"></div></div>';
          const showTurnPot = turnPot === 'needed';
          out += '<div style="display:flex;justify-content:space-between;align-items:center;margin-left:10px;margin-right:4px;margin-top:4px;">'
            + (showTurnPot
                ? '<span style="font-size:11px;color:rgba(255,200,60,1);">⚠ Voltear comida</span>'
                : '<span style="font-size:11px;color:var(--secondary-text-color);">' + progress + '%</span>')
            + '<span style="font-size:11px;color:var(--secondary-text-color);">' + fmtTime(leftTime) + '</span>'
            + '</div>';
        }
        if (isDone) {
          out += '<div style="margin-left:10px;margin-right:4px;margin-top:4px;">'
            + '<span style="font-size:11px;color:' + si.color + ';">✓ La comida está lista</span></div>';
        }
        return out;
      ]]]
    styles:
      card:
        - border-radius: 12px
        - padding: 3% 4% 4% 4%
        - box-shadow: 0px 2px 6px rgba(0, 0, 0, 0.2)
        - background-color: var(--card-background-color)
      grid:
        - grid-template-areas: '"i n" "i s"'
        - grid-template-columns: 32px auto
        - align-items: center
      icon:
        - color: |
            [[[
              const s = entity.state;
              if (s === 'unavailable')                                                     return 'rgba(128,128,128,0.4)';
              if (['cooking','preheat','crispyroast','degrease','keepwarm'].includes(s))   return 'rgba(255,140,0,1)';
              if (['cooked','preheatfinish','keepwarmfinish'].includes(s))                 return 'rgba(80,220,120,1)';
              if (['pause','pause2','preheatpause','keepwarmpause'].includes(s))           return 'rgba(255,200,60,1)';
              if (s === 'appointment')                                                     return 'rgba(0,200,255,1)';
              return 'rgba(128,128,128,1)';
            ]]]
        - background-color: |
            [[[
              const s = entity.state;
              if (s === 'unavailable')                                                     return 'rgba(128,128,128,0.08)';
              if (['cooking','preheat','crispyroast','degrease','keepwarm'].includes(s))   return 'rgba(255,140,0,0.2)';
              if (['cooked','preheatfinish','keepwarmfinish'].includes(s))                 return 'rgba(80,220,120,0.2)';
              if (['pause','pause2','preheatpause','keepwarmpause'].includes(s))           return 'rgba(255,200,60,0.2)';
              if (s === 'appointment')                                                     return 'rgba(0,200,255,0.2)';
              return 'rgba(128,128,128,0.2)';
            ]]]
        - padding: 4px
        - border-radius: 50%
        - width: 26px
        - height: 26px
      name:
        - font-weight: bold
        - font-size: 15px
        - color: var(--primary-text-color)
        - justify-self: start
        - margin-left: 10px
      state:
        - justify-self: start
        - width: 100%
        - margin-top: 4px

  # ── Valores actuales (tap = slider preciso) ──
  - type: horizontal-stack
    cards:
      - type: custom:button-card
        entity: number.air_fryer_temperatura_objetivo
        name: Temperatura
        label: |
          [[[
            const v = parseFloat(states['number.air_fryer_temperatura_objetivo']?.state);
            return isNaN(v) ? '—' : Math.round(v) + ' °C';
          ]]]
        show_state: false
        show_label: true
        icon: mdi:thermometer
        tap_action:
          action: more-info
        styles:
          card:
            - border-radius: 12px
            - background-color: var(--card-background-color)
            - box-shadow: 0px 2px 6px rgba(0, 0, 0, 0.2)
            - padding: 10% 4%
            - opacity: |
                [[[
                  return states['sensor.air_fryer_estado']?.state === 'unavailable' ? '0.4' : '1';
                ]]]
          name:
            - font-size: 11px
            - color: var(--secondary-text-color)
            - margin-top: 4px
          label:
            - font-size: 19px
            - font-weight: bold
            - color: var(--primary-text-color)
          icon:
            - color: rgba(255, 140, 0, 0.85)
            - width: 22px

      - type: custom:button-card
        entity: number.air_fryer_tiempo_objetivo
        name: Tiempo
        label: |
          [[[
            const raw = states['number.air_fryer_tiempo_objetivo']?.state;
            if (!raw || raw === 'unavailable') return '—';
            const m = parseInt(raw);
            if (isNaN(m) || m <= 0) return '—';
            const h = Math.floor(m / 60); const min = m % 60;
            return h > 0 ? h + 'h ' + min + 'min' : min + ' min';
          ]]]
        show_state: false
        show_label: true
        icon: mdi:timer-outline
        tap_action:
          action: more-info
        styles:
          card:
            - border-radius: 12px
            - background-color: var(--card-background-color)
            - box-shadow: 0px 2px 6px rgba(0, 0, 0, 0.2)
            - padding: 10% 4%
            - opacity: |
                [[[
                  return states['sensor.air_fryer_estado']?.state === 'unavailable' ? '0.4' : '1';
                ]]]
          name:
            - font-size: 11px
            - color: var(--secondary-text-color)
            - margin-top: 4px
          label:
            - font-size: 19px
            - font-weight: bold
            - color: var(--primary-text-color)
          icon:
            - color: rgba(255, 140, 0, 0.85)
            - width: 22px

  # ── +/− temperatura y tiempo ──
  - type: horizontal-stack
    cards:
      - type: custom:button-card
        icon: mdi:thermometer-minus
        name: "−5 °C"
        tap_action:
          action: call-service
          service: number.set_value
          service_data:
            entity_id: number.air_fryer_temperatura_objetivo
            value: "[[[ return Math.max(40, (parseFloat(states['number.air_fryer_temperatura_objetivo'].state) || 180) - 5); ]]]"
        styles:
          card:
            - border-radius: 12px
            - background-color: var(--card-background-color)
            - box-shadow: 0px 2px 6px rgba(0, 0, 0, 0.2)
            - padding: 8% 4%
            - opacity: |
                [[[
                  return states['sensor.air_fryer_estado']?.state === 'unavailable' ? '0.35' : '1';
                ]]]
          icon:
            - color: rgba(255, 140, 0, 0.85)
            - width: 20px
          name:
            - font-size: 11px
            - color: var(--secondary-text-color)

      - type: custom:button-card
        icon: mdi:thermometer-plus
        name: "+5 °C"
        tap_action:
          action: call-service
          service: number.set_value
          service_data:
            entity_id: number.air_fryer_temperatura_objetivo
            value: "[[[ return Math.min(200, (parseFloat(states['number.air_fryer_temperatura_objetivo'].state) || 180) + 5); ]]]"
        styles:
          card:
            - border-radius: 12px
            - background-color: var(--card-background-color)
            - box-shadow: 0px 2px 6px rgba(0, 0, 0, 0.2)
            - padding: 8% 4%
            - opacity: |
                [[[
                  return states['sensor.air_fryer_estado']?.state === 'unavailable' ? '0.35' : '1';
                ]]]
          icon:
            - color: rgba(255, 140, 0, 0.85)
            - width: 20px
          name:
            - font-size: 11px
            - color: var(--secondary-text-color)

      - type: custom:button-card
        icon: mdi:timer-minus-outline
        name: "−5 min"
        tap_action:
          action: call-service
          service: number.set_value
          service_data:
            entity_id: number.air_fryer_tiempo_objetivo
            value: "[[[ return Math.max(1, (parseFloat(states['number.air_fryer_tiempo_objetivo'].state) || 15) - 5); ]]]"
        styles:
          card:
            - border-radius: 12px
            - background-color: var(--card-background-color)
            - box-shadow: 0px 2px 6px rgba(0, 0, 0, 0.2)
            - padding: 8% 4%
            - opacity: |
                [[[
                  return states['sensor.air_fryer_estado']?.state === 'unavailable' ? '0.35' : '1';
                ]]]
          icon:
            - color: rgba(255, 140, 0, 0.85)
            - width: 20px
          name:
            - font-size: 11px
            - color: var(--secondary-text-color)

      - type: custom:button-card
        icon: mdi:timer-plus-outline
        name: "+5 min"
        tap_action:
          action: call-service
          service: number.set_value
          service_data:
            entity_id: number.air_fryer_tiempo_objetivo
            value: "[[[ return Math.min(1440, (parseFloat(states['number.air_fryer_tiempo_objetivo'].state) || 15) + 5); ]]]"
        styles:
          card:
            - border-radius: 12px
            - background-color: var(--card-background-color)
            - box-shadow: 0px 2px 6px rgba(0, 0, 0, 0.2)
            - padding: 8% 4%
            - opacity: |
                [[[
                  return states['sensor.air_fryer_estado']?.state === 'unavailable' ? '0.35' : '1';
                ]]]
          icon:
            - color: rgba(255, 140, 0, 0.85)
            - width: 20px
          name:
            - font-size: 11px
            - color: var(--secondary-text-color)

  # ── Acciones ──
  - type: horizontal-stack
    cards:
      - type: custom:button-card
        entity: switch.air_fryer_cocinar
        name: |
          [[[
            return states['switch.air_fryer_cocinar']?.state === 'on' ? 'Parar' : 'Iniciar';
          ]]]
        icon: |
          [[[
            return states['switch.air_fryer_cocinar']?.state === 'on' ? 'mdi:stop-circle' : 'mdi:play-circle';
          ]]]
        tap_action:
          action: toggle
        styles:
          card:
            - border-radius: 12px
            - box-shadow: 0px 2px 6px rgba(0, 0, 0, 0.2)
            - padding: 8% 4%
            - opacity: |
                [[[
                  return states['sensor.air_fryer_estado']?.state === 'unavailable' ? '0.35' : '1';
                ]]]
            - background-color: |
                [[[
                  if (states['sensor.air_fryer_estado']?.state === 'unavailable') return 'var(--card-background-color)';
                  return states['switch.air_fryer_cocinar']?.state === 'on'
                    ? 'rgba(255,80,80,0.15)' : 'rgba(80,220,120,0.12)';
                ]]]
          icon:
            - color: |
                [[[
                  if (states['sensor.air_fryer_estado']?.state === 'unavailable') return 'rgba(128,128,128,0.6)';
                  return states['switch.air_fryer_cocinar']?.state === 'on'
                    ? 'rgba(255,80,80,1)' : 'rgba(80,220,120,1)';
                ]]]
            - width: 26px
          name:
            - font-size: 12px
            - font-weight: bold
            - color: var(--primary-text-color)

      - type: custom:button-card
        name: Pausar
        icon: mdi:pause-circle
        tap_action:
          action: call-service
          service: button.press
          service_data:
            entity_id: button.air_fryer_pausar
        styles:
          card:
            - border-radius: 12px
            - box-shadow: 0px 2px 6px rgba(0, 0, 0, 0.2)
            - padding: 8% 4%
            - opacity: |
                [[[
                  return states['sensor.air_fryer_estado']?.state === 'unavailable' ? '0.35' : '1';
                ]]]
            - background-color: rgba(255, 200, 60, 0.1)
          icon:
            - color: rgba(255, 200, 60, 1)
            - width: 26px
          name:
            - font-size: 12px
            - font-weight: bold
            - color: var(--primary-text-color)

      - type: custom:button-card
        name: Reanudar
        icon: mdi:play-pause
        tap_action:
          action: call-service
          service: button.press
          service_data:
            entity_id: button.air_fryer_reanudar
        styles:
          card:
            - border-radius: 12px
            - box-shadow: 0px 2px 6px rgba(0, 0, 0, 0.2)
            - padding: 8% 4%
            - opacity: |
                [[[
                  return states['sensor.air_fryer_estado']?.state === 'unavailable' ? '0.35' : '1';
                ]]]
            - background-color: rgba(0, 200, 255, 0.1)
          icon:
            - color: rgba(0, 200, 255, 1)
            - width: 26px
          name:
            - font-size: 12px
            - font-weight: bold
            - color: var(--primary-text-color)

      - type: custom:button-card
        entity: switch.air_fryer_precalentar
        name: Precalentar
        icon: mdi:thermometer-alert
        tap_action:
          action: toggle
        styles:
          card:
            - border-radius: 12px
            - box-shadow: 0px 2px 6px rgba(0, 0, 0, 0.2)
            - padding: 8% 4%
            - opacity: |
                [[[
                  return states['sensor.air_fryer_estado']?.state === 'unavailable' ? '0.35' : '1';
                ]]]
            - background-color: |
                [[[
                  if (states['sensor.air_fryer_estado']?.state === 'unavailable') return 'var(--card-background-color)';
                  return states['switch.air_fryer_precalentar']?.state === 'on'
                    ? 'rgba(255,140,0,0.2)' : 'var(--card-background-color)';
                ]]]
          icon:
            - color: |
                [[[
                  if (states['sensor.air_fryer_estado']?.state === 'unavailable') return 'rgba(128,128,128,0.4)';
                  return states['switch.air_fryer_precalentar']?.state === 'on'
                    ? 'rgba(255,140,0,1)' : 'rgba(128,128,128,0.6)';
                ]]]
            - width: 26px
          name:
            - font-size: 12px
            - font-weight: bold
            - color: var(--primary-text-color)
```

---

## Requisitos

- `custom:button-card` instalado via HACS
- Vista `/lovelace/air-fryer` creada manualmente en HA (la card informativa navega hacia ella)
- Entity IDs asumidos: `sensor.air_fryer_estado`, `number.air_fryer_temperatura_objetivo`, etc. Ajustar si los IDs difieren.
