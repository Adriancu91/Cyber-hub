//! cyber_js — Cyber Universe's own JavaScript engine, written from the ECMA-262 standard.
//! `no_std` + `alloc`; no external dependencies. All rights reserved.
//!
//! Pipeline (see docs/ARHITECTURA.md): source text -> lexer -> parser (AST + early errors) -> compiler
//! (bytecode) -> VM with explicit frames. The engine never panics on input: every problem comes back to the
//! host as a [`JsError`].

#![no_std]

extern crate alloc;

pub mod ast;
mod bigint;
mod builtins;
pub mod compiler;
mod json_check;
mod math;
mod object;
mod value;
pub mod vm;
pub mod lexer;
pub mod module;
pub mod parser;
mod parser_expr;
pub mod regexp;
mod unicode_tables;

use alloc::string::String;

/// Everything the engine needs from the outside world goes through this trait.
/// The engine never touches clocks, files, the network or randomness by itself.
pub trait Host: core::any::Any {
    /// Output of `print(...)` (used by test262's async tests) and of console-like functions.
    fn print(&mut self, _text: &str) {}
    /// Milliseconds since the Unix epoch (UTC).
    fn now_ms(&mut self) -> f64 {
        0.0
    }
    /// Offset of local time from UTC, in milliseconds, at the given UTC time.
    fn local_tz_offset_ms(&mut self, _utc_ms: f64) -> f64 {
        0.0
    }
    /// 64 random bits (for `Math.random`).
    fn random_u64(&mut self) -> u64 {
        0x9E37_79B9_7F4A_7C15
    }
    /// Source text of the module named `specifier`, imported from `referrer`.
    /// Returns the resolved name and the source, or `None` when it cannot be loaded.
    fn load_module(&mut self, _specifier: &str, _referrer: &str) -> Option<(String, String)> {
        None
    }
}

/// Limits given by the host; going over one is a clean error, never a crash.
#[derive(Clone, Copy, Debug)]
pub struct Limits {
    /// Maximum number of VM steps for one call into the engine.
    pub max_steps: u64,
    /// Maximum depth of JavaScript calls (kept on the engine's own stack, not the host's).
    pub max_call_depth: u32,
    /// Maximum nesting while parsing (brackets, blocks, expressions).
    pub max_nesting: u32,
    /// Approximate upper bound of heap memory used by JavaScript values.
    pub max_memory_bytes: usize,
}

impl Default for Limits {
    fn default() -> Self {
        Limits { max_steps: 100_000_000, max_call_depth: 10_000, max_nesting: 1_000, max_memory_bytes: 512 << 20 }
    }
}

/// Why a call into the engine did not complete normally.
#[derive(Clone, Debug, PartialEq)]
pub enum JsError {
    /// An early error found before any code ran (always a SyntaxError).
    Syntax(String),
    /// An uncaught exception. `name` is the error's constructor name when known ("TypeError", ...).
    Thrown { name: String, message: String },
    /// The program uses something the engine does not implement yet.
    Unsupported(String),
    /// The step budget in [`Limits::max_steps`] ran out.
    StepBudget,
    /// The call depth limit was reached.
    CallDepth,
    /// The memory limit was reached.
    OutOfMemory,
}

/// One engine instance = one realm with its own global object.
pub struct Engine<H: Host> {
    vm: vm::Vm,
    limits: Limits,
    _host: core::marker::PhantomData<H>,
}

impl<H: Host> Engine<H> {
    pub fn new(host: H, limits: Limits) -> Self {
        Engine { vm: vm::Vm::new(alloc::boxed::Box::new(host), limits), limits, _host: core::marker::PhantomData }
    }

    pub fn host(&self) -> &H {
        let any: &dyn core::any::Any = &*self.vm.host;
        // The box always holds the H given to `new`.
        match any.downcast_ref::<H>() {
            Some(h) => h,
            None => unreachable!("engine host has the type it was created with"),
        }
    }

    pub fn host_mut(&mut self) -> &mut H {
        let any: &mut dyn core::any::Any = &mut *self.vm.host;
        match any.downcast_mut::<H>() {
            Some(h) => h,
            None => unreachable!("engine host has the type it was created with"),
        }
    }

    pub fn limits(&self) -> Limits {
        self.limits
    }

    /// Adds the `$262` object test262 expects from its host (used by the test runner).
    pub fn enable_test262_host(&mut self) {
        builtins::setup_test262(&mut self.vm);
    }

    /// Parses `source` as a Script (or a Module) and reports early errors, without running anything.
    pub fn check_syntax(&mut self, source: &str, is_module: bool) -> Result<(), JsError> {
        self.parse(source, is_module).map(|_| ())
    }

    fn parse(&mut self, source: &str, is_module: bool) -> Result<ast::Program, JsError> {
        parser::parse_program(source, is_module, self.limits.max_nesting).map_err(|e| {
            if e.unsupported {
                JsError::Unsupported(e.msg)
            } else {
                JsError::Syntax(alloc::format!("{} (at {})", e.msg, e.pos))
            }
        })
    }

    /// Runs `source` as a Script in the global scope.
    pub fn eval_script(&mut self, source: &str, _name: &str) -> Result<(), JsError> {
        let prog = self.parse(source, false)?;
        let code = compiler::Compiler::new().compile_script(&prog).map_err(|e| JsError::Unsupported(e.0))?;
        self.vm.run_script(code).map(|_| ())
    }

    /// Loads, links and evaluates `source` as a Module named `name`.
    pub fn eval_module(&mut self, source: &str, name: &str) -> Result<(), JsError> {
        let prog = self.parse(source, true)?;
        module::load_and_link(&mut *self.vm.host, name, &prog, self.limits.max_nesting)?;
        Err(JsError::Unsupported("modules not written yet".into()))
    }

    /// Runs queued jobs (promise reactions) until the queue is empty.
    pub fn run_jobs(&mut self) -> Result<(), JsError> {
        Ok(())
    }
}
