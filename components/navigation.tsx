'use client'

import Link from 'next/link'
import { useState } from 'react'
import { Menu, X } from 'lucide-react'

export function Navigation() {
  const [isOpen, setIsOpen] = useState(false)

  return (
    <nav className="sticky top-0 z-50 bg-white shadow-sm border-b border-gray-200">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          {/* Logo */}
          <Link href="/" className="flex items-center gap-2">
            <div className="w-10 h-10 bg-[#E63946] rounded-lg flex items-center justify-center text-white font-bold">
              BB
            </div>
            <span className="hidden sm:block text-xl font-bold text-[#1F2937]">
              BloodBridge Bangladesh
            </span>
            <span className="sm:hidden text-lg font-bold text-[#1F2937]">
              BloodBridge
            </span>
          </Link>

          {/* Desktop Menu */}
          <div className="hidden md:flex items-center gap-1">
            <NavLink href="/">Home</NavLink>
            <NavLink href="/find-donor">Find Donor</NavLink>
            <NavLink href="/emergency-request">Emergency</NavLink>
            <NavLink href="/hospitals">Hospitals</NavLink>
            <NavLink href="/blood-banks">Blood Banks</NavLink>
            <NavLink href="#about">About</NavLink>
            <NavLink href="#contact">Contact</NavLink>
          </div>

          {/* Auth Buttons */}
          <div className="hidden md:flex items-center gap-3">
            <Link
              href="/login"
              className="px-4 py-2 text-[#E63946] hover:bg-red-50 rounded-lg transition font-medium"
            >
              Login
            </Link>
            <Link
              href="/register"
              className="px-4 py-2 bg-[#E63946] text-white hover:bg-red-700 rounded-lg transition font-medium shadow-md hover:shadow-lg"
            >
              Register
            </Link>
          </div>

          {/* Mobile Menu Button */}
          <button
            className="md:hidden p-2 hover:bg-gray-100 rounded-lg"
            onClick={() => setIsOpen(!isOpen)}
          >
            {isOpen ? <X size={24} /> : <Menu size={24} />}
          </button>
        </div>

        {/* Mobile Menu */}
        {isOpen && (
          <div className="md:hidden pb-4 border-t border-gray-200">
            <div className="flex flex-col gap-2 mt-4">
              <MobileNavLink href="/">Home</MobileNavLink>
              <MobileNavLink href="/find-donor">Find Donor</MobileNavLink>
              <MobileNavLink href="/emergency-request">Emergency</MobileNavLink>
              <MobileNavLink href="/hospitals">Hospitals</MobileNavLink>
              <MobileNavLink href="/blood-banks">Blood Banks</MobileNavLink>
              <MobileNavLink href="#about">About</MobileNavLink>
              <MobileNavLink href="#contact">Contact</MobileNavLink>
              <div className="flex flex-col gap-2 mt-2 pt-2 border-t border-gray-200">
                <Link
                  href="/login"
                  className="px-4 py-2 text-center text-[#E63946] hover:bg-red-50 rounded-lg transition font-medium"
                >
                  Login
                </Link>
                <Link
                  href="/register"
                  className="px-4 py-2 bg-[#E63946] text-white hover:bg-red-700 rounded-lg transition font-medium"
                >
                  Register
                </Link>
              </div>
            </div>
          </div>
        )}
      </div>
    </nav>
  )
}

function NavLink({ href, children }: { href: string; children: React.ReactNode }) {
  return (
    <Link
      href={href}
      className="px-3 py-2 text-gray-700 hover:text-[#E63946] hover:bg-red-50 rounded-lg transition text-sm font-medium"
    >
      {children}
    </Link>
  )
}

function MobileNavLink({ href, children }: { href: string; children: React.ReactNode }) {
  return (
    <Link
      href={href}
      className="px-4 py-2 text-gray-700 hover:text-[#E63946] hover:bg-red-50 rounded-lg transition font-medium"
    >
      {children}
    </Link>
  )
}
