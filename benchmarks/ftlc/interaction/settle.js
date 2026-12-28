/**
 * Pressing during the inertial glide ends the first move synchronously.
 * Wait for the next gesture before publishing an intermediate view. A tap
 * without movement still publishes the stopped view on release.
 */
export function publishViewAtRest(map, publish) {
  const element = map.getCanvasContainer()
  const pointers = new Set()
  const listeners = new AbortController()
  const options = {capture:true, passive:true, signal:listeners.signal}
  let interrupted
  const cancel = () => {interrupted = undefined}
  function release(event) {
    if (!pointers.delete(event.pointerId) || pointers.size || !interrupted) return
    const stopped = interrupted
    cancel()
    if (!map.isMoving()) publish(stopped)
  }
  element.addEventListener('pointerdown', e => pointers.add(e.pointerId), options)
  const win = element.ownerDocument.defaultView
  win.addEventListener('pointerup', release, options)
  win.addEventListener('pointercancel', release, options)
  win.addEventListener('blur', () => {
    pointers.clear()
    if (interrupted && !map.isMoving()) publish(interrupted)
    cancel()
  }, options)
  map.on('movestart', cancel)
  map.on('moveend', event => {
    if (pointers.size) interrupted = event
    else publish(event)
  })
  map.once('remove', () => listeners.abort())
}
